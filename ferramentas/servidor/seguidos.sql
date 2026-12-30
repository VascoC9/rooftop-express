-- dias seguidos no desafio, 1 dia para quem entra por convite e pedidos de amizade pelo nome
alter table private.players add column if not exists streak int not null default 0, add column if not exists streak_day date;
create table if not exists private.asks (
  a uuid not null references private.players(id) on delete cascade,
  b uuid not null references private.players(id) on delete cascade,
  no boolean not null default false,
  at timestamptz not null default now(),
  primary key (a, b), check (a <> b)
);
create index if not exists asks_b on private.asks (b);
alter table private.asks enable row level security;

-- junta dois jogadores; se quem chega for novo, conta como convite e ganha 1 dia sem anúncios
create or replace function private.link(novo uuid, antigo uuid) returns void language plpgsql security definer set search_path to '' as $f$
declare mine timestamptz; theirs timestamptz; n int;
begin
  select created_at into mine from private.players where id = novo;
  select created_at into theirs from private.players where id = antigo;
  if mine > now() - interval '7 days' and theirs < mine and not exists (select 1 from private.friends where a = novo and b = antigo) then
    insert into private.invites (inviter, invitee) values (antigo, novo) on conflict (invitee) do nothing;
    get diagnostics n = row_count;
    if n > 0 then
      update private.players set adfree_until = greatest(coalesce(adfree_until, now()), now()) + interval '1 day' where id = novo;
    end if;
  end if;
  insert into private.friends (a, b) values (novo, antigo), (antigo, novo) on conflict do nothing;
  delete from private.asks where (a = novo and b = antigo) or (a = antigo and b = novo);
end $f$;
revoke all on function private.link(uuid, uuid) from public, anon, authenticated;

-- com o código ficam logo amigos; com o nome fica um pedido que o outro aceita
create or replace function private.add_friend(cd text) returns text language plpgsql security definer set search_path to '' as $f$
declare u uuid := auth.uid(); o uuid; nome boolean := false;
begin
  if u is null or not exists (select 1 from private.players where id = u) then return 'login'; end if;
  select id into o from private.players where code = regexp_replace(upper(btrim(cd)), '^RX-?', '');
  if o is null then nome := true; select id into o from private.players where nick_key = private.nick_key(btrim(cd)); end if;
  if o is null then return 'badcode'; end if;
  if o = u then return 'self'; end if;
  if exists (select 1 from private.friends where a = u and b = o) then return 'ok'; end if;
  if (select count(*) from private.friends where a = u) >= 200 or (select count(*) from private.friends where a = o) >= 200 then return 'full'; end if;
  if nome and not exists (select 1 from private.asks where a = o and b = u) then
    if exists (select 1 from private.asks where a = u and b = o) then return 'asked'; end if;
    if (select count(*) from private.asks where a = u) >= 50 then return 'full'; end if;
    insert into private.asks (a, b) values (u, o) on conflict do nothing;
    return 'asked';
  end if;
  perform private.link(u, o);
  return 'ok';
end $f$;

create or replace function private.answer_friend(nm text, yes boolean) returns text language plpgsql security definer set search_path to '' as $f$
declare u uuid := auth.uid(); o uuid;
begin
  if u is null then return 'login'; end if;
  select p.id into o from private.players p join private.asks k on k.a = p.id and k.b = u where p.nick_key = private.nick_key(nm);
  if o is null then return 'badcode'; end if;
  if not coalesce(yes, false) then update private.asks set no = true where a = o and b = u; return 'ok'; end if;
  if (select count(*) from private.friends where a = u) >= 200 or (select count(*) from private.friends where a = o) >= 200 then return 'full'; end if;
  perform private.link(o, u);
  return 'ok';
end $f$;
create or replace function public.answer_friend(nm text, yes boolean) returns text language sql set search_path to '' as $f$ select private.answer_friend(nm, yes) $f$;
revoke all on function private.answer_friend(text, boolean), public.answer_friend(text, boolean) from public, anon;
grant execute on function private.answer_friend(text, boolean), public.answer_friend(text, boolean) to authenticated;

-- 7 dias seguidos de desafio dão 1 dia sem anúncios
create or replace function private.day_submit(d date, pts int, secs int) returns text language plpgsql security definer set search_path to '' as $f$
declare u uuid := auth.uid(); prev timestamptz; hoje date := (now() at time zone 'UTC')::date; p record; n int;
begin
  select streak, streak_day into p from private.players where id = u for update;
  if u is null or not found then return 'login'; end if;
  if d is null or pts is null or secs is null or pts < 1 or pts > 5000 or pts > 10 + secs * 3 then return 'bad'; end if;
  if d <> hoje and not (d = hoje - 1 and extract(hour from now() at time zone 'UTC') < 1) then return 'late'; end if;
  select max(at) into prev from private.daily where player_id = u; -- ritmo próprio: não depende dos outros modos
  if prev is not null and extract(epoch from now() - prev) < secs * 0.8 then return 'bad'; end if;
  insert into private.daily (day, player_id, points) values (d, u, pts)
    on conflict (day, player_id) do update set points = excluded.points, at = now() where private.daily.points < excluded.points;
  if p.streak_day is null or d > p.streak_day then
    n := case when p.streak_day = d - 1 then p.streak + 1 else 1 end;
    update private.players set streak = n, streak_day = d,
      adfree_until = case when n % 7 = 0 then greatest(coalesce(adfree_until, now()), now()) + interval '1 day' else adfree_until end
      where id = u;
  end if;
  return 'ok';
end $f$;

create or replace function private.sync(five boolean, lv integer) returns jsonb language plpgsql security definer set search_path to '' as $f$
declare u uuid := auth.uid(); r jsonb;
begin
  update private.players set lvl = greatest(lvl, least(greatest(coalesce(lv, 0), 0), 2000)) where id = u;
  r := private.perks(coalesce(five, false) or coalesce(lv, 0) >= 5);
  if r is null then return null; end if;
  return r || (select jsonb_build_object('st', p.streak, 'sd', p.streak_day) from private.players p where p.id = u)
    || jsonb_build_object('asks', (select coalesce(jsonb_agg(p.nick order by k.at), '[]'::jsonb)
      from private.asks k join private.players p on p.id = k.a where k.b = u and not k.no),
    'list', (select coalesce(jsonb_agg(jsonb_build_object(
      'nick', p.nick, 'cc', p.cc, 'code', 'RX-' || p.code, 'lv', p.lvl,
      'inv', case when i.id is null then null when i.done_at is null then 'w' else 'd' end, 'days', coalesce(i.days, 0)) order by p.nick), '[]'::jsonb)
    from private.friends f join private.players p on p.id = f.b
    left join private.invites i on i.inviter = u and i.invitee = p.id where f.a = u));
end $f$;
-- quem já jogou o desafio antes disto conta desde o último dia
update private.players p set streak = 1, streak_day = q.d from (select player_id, max(day) d from private.daily group by 1) q where q.player_id = p.id and p.streak_day is null;
