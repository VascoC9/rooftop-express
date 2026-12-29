
create table private.invites (id bigint generated always as identity primary key, inviter uuid not null references private.players(id) on delete cascade, invitee uuid unique references private.players(id) on delete set null, at timestamptz not null default now(), done_at timestamptz, days int not null default 0);
alter table private.players add column adfree_until timestamptz;
create or replace function private.add_friend(cd text) returns text language plpgsql security definer set search_path to '' as $f$
declare u uuid := auth.uid(); o uuid; mine timestamptz; theirs timestamptz;
begin
  select created_at into mine from private.players where id = u;
  if u is null or mine is null then return 'login'; end if;
  select id, created_at into o, theirs from private.players where code = regexp_replace(upper(btrim(cd)), '^RX-?', '');
  if o is null then return 'badcode'; end if;
  if o = u then return 'self'; end if;
  if (select count(*) from private.friends where a = u) >= 200 or (select count(*) from private.friends where a = o) >= 200 then return 'full'; end if;
  if mine > now() - interval '7 days' and theirs < mine and not exists (select 1 from private.friends where a = u and b = o) then
    insert into private.invites (inviter, invitee) values (o, u) on conflict (invitee) do nothing;
  end if;
  insert into private.friends (a, b) values (u, o), (o, u) on conflict do nothing;
  return 'ok';
end $f$;
create function private.perks(five boolean) returns jsonb language plpgsql security definer set search_path to '' as $f$
declare u uuid := auth.uid(); v private.invites; d int;
begin
  if u is null or not exists (select 1 from private.players where id = u) then return null; end if;
  if five then
    select * into v from private.invites where invitee = u and done_at is null for update;
    if found then
      perform 1 from private.players where id = v.inviter for update;
      d := case when exists (select 1 from private.invites where inviter = v.inviter and done_at is not null) then 2 else 5 end;
      d := greatest(0, least(d, 14 - (select coalesce(sum(days), 0) from private.invites where inviter = v.inviter and done_at > now() - interval '30 days')::int));
      update private.invites set done_at = now(), days = d where id = v.id;
      if d > 0 then
        update private.players set adfree_until = greatest(coalesce(adfree_until, now()), now()) + make_interval(days => d) where id = v.inviter;
      end if;
    end if;
  end if;
  return (select jsonb_build_object(
    'secs', greatest(0, ceil(extract(epoch from coalesce(p.adfree_until, now()) - now())))::int,
    'friends', (select count(*) from private.invites i where i.inviter = u and i.done_at is not null),
    'days', (select coalesce(sum(i.days), 0) from private.invites i where i.inviter = u))
    from private.players p where p.id = u);
end $f$;
create function public.perks(five boolean default false) returns jsonb language sql set search_path to '' as $f$ select private.perks(five) $f$;
