-- lista de amigos com o progresso de cada um e o estado do convite
alter table private.players add column if not exists lvl smallint not null default 0;
create or replace function private.sync(five boolean, lv int) returns jsonb language plpgsql security definer set search_path to '' as $f$
declare u uuid := auth.uid(); r jsonb;
begin
  update private.players set lvl = greatest(lvl, least(greatest(coalesce(lv, 0), 0), 2000)) where id = u;
  r := private.perks(coalesce(five, false) or coalesce(lv, 0) >= 5);
  if r is null then return null; end if;
  return r || jsonb_build_object('list', (select coalesce(jsonb_agg(jsonb_build_object(
      'nick', p.nick, 'cc', p.cc, 'code', 'RX-' || p.code, 'lv', p.lvl,
      'inv', case when i.id is null then null when i.done_at is null then 'w' else 'd' end, 'days', coalesce(i.days, 0)) order by p.nick), '[]'::jsonb)
    from private.friends f join private.players p on p.id = f.b
    left join private.invites i on i.inviter = u and i.invitee = p.id where f.a = u));
end $f$;
create or replace function public.sync(five boolean default false, lv int default 0) returns jsonb language sql set search_path to '' as $f$ select private.sync(five, lv) $f$;
revoke all on function private.sync(boolean, int), public.sync(boolean, int) from public, anon;
grant execute on function private.sync(boolean, int), public.sync(boolean, int) to authenticated;
