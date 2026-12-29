-- desafio do dia: uma pontuação por jogador e por dia (dia em UTC). Já aplicado no Supabase (daily_challenge, daily_own_pace)
create table private.daily (day date not null, player_id uuid not null references private.players(id) on delete cascade,
  points int not null check (points between 1 and 5000), at timestamptz not null default now(), primary key (day, player_id));
create index daily_player on private.daily (player_id);
alter table private.daily enable row level security;
create or replace function private.day_submit(d date, pts int, secs int) returns text language plpgsql security definer set search_path to '' as $f$
declare u uuid := auth.uid(); prev timestamptz; hoje date := (now() at time zone 'UTC')::date;
begin
  if u is null or not exists (select 1 from private.players where id = u) then return 'login'; end if;
  if d is null or pts is null or secs is null or pts < 1 or pts > 5000 or pts > 10 + secs * 3 then return 'bad'; end if;
  if d <> hoje and not (d = hoje - 1 and extract(hour from now() at time zone 'UTC') < 1) then return 'late'; end if;
  select max(at) into prev from private.daily where player_id = u; -- ritmo próprio: não depende dos outros modos
  if prev is not null and extract(epoch from now() - prev) < secs * 0.8 then return 'bad'; end if;
  insert into private.daily (day, player_id, points) values (d, u, pts)
    on conflict (day, player_id) do update set points = excluded.points, at = now() where private.daily.points < excluded.points;
  return 'ok';
end $f$;
create or replace function private.day_board(d date, scope text) returns jsonb language plpgsql stable security definer set search_path to '' as $f$
declare u uuid := auth.uid(); c text; r jsonb;
begin
  if u is null then return null; end if;
  select cc into c from private.players where id = u;
  with q as (select p.id, p.nick, p.cc, b.points, row_number() over (order by b.points desc, b.at, p.id) as pos
    from private.daily b join private.players p on p.id = b.player_id
    where b.day = d and (scope = 'world' or (scope = 'country' and p.cc = c)
      or (scope = 'friends' and (p.id = u or p.id in (select f.b from private.friends f where f.a = u))))),
  mine as (select pos from q where id = u)
  select jsonb_build_object('total', (select count(*) from q), 'rows', coalesce(jsonb_agg(
      jsonb_build_object('pos', pos, 'nick', nick, 'cc', cc, 'points', points, 'me', id = u) order by pos), '[]'::jsonb)) into r
  from q where pos <= 10 or pos between (select pos from mine) - 1 and (select pos from mine) + 1;
  return r;
end $f$;
create or replace function public.day_submit(d date, pts int, secs int) returns text language sql set search_path to '' as $f$ select private.day_submit(d, pts, secs) $f$;
create or replace function public.day_board(d date, scope text) returns jsonb language sql stable set search_path to '' as $f$ select private.day_board(d, scope) $f$;
revoke all on function private.day_submit(date,int,int), public.day_submit(date,int,int), private.day_board(date,text), public.day_board(date,text) from public, anon;
grant execute on function private.day_submit(date,int,int), public.day_submit(date,int,int), private.day_board(date,text), public.day_board(date,text) to authenticated;
