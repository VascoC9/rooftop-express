create or replace function public.add_friend(cd text) returns text language sql as $$ select private.add_friend(cd) $$;
do $t$
declare ids uuid[] := array(select gen_random_uuid() from generate_series(1,10)); i int; s text := '';
begin
  for i in 1..10 loop insert into auth.users values(ids[i]); insert into private.players values(ids[i],'n'||i,'ZZ990'||(i%10),now()-interval '1 hour'+make_interval(mins=>i)); end loop;
  update private.players set created_at=now()-interval '20 days' where id=ids[1]; update private.players set created_at=now()-interval '9 days' where id=ids[10];
  for i in 2..8 loop
    perform set_config('t.u',ids[i]::text,true); s:=s||public.add_friend('RX-ZZ9901')||' '; perform public.perks(false); perform public.perks(true); perform public.perks(true);
    perform set_config('t.u',ids[1]::text,true); s:=s||public.perks(false)::text||E'\n';
  end loop;
  perform set_config('t.u',ids[2]::text,true); s:=s||'convidado '||public.perks(true)::text; perform public.add_friend('ZZ9903'); perform public.perks(true);
  perform set_config('t.u',ids[3]::text,true); s:=s||E'\nsegundo codigo '||public.perks(true)::text;
  perform set_config('t.u',ids[1]::text,true); perform public.add_friend('ZZ9909'); perform public.perks(true); perform set_config('t.u',ids[9]::text,true); perform public.add_friend('ZZ9901'); perform public.perks(true); s:=s||E'\nantigo adiciona novo '||public.perks(true)::text;
  perform set_config('t.u',ids[10]::text,true); perform public.add_friend('ZZ9904'); perform public.perks(true); perform set_config('t.u',ids[4]::text,true); s:=s||E'\njogador com 9 dias '||public.perks(true)::text;
  update private.invites set done_at=done_at-interval '31 days'; update private.players set created_at=now() where id=ids[10]; perform set_config('t.u',ids[10]::text,true); delete from private.friends where a=ids[10] or b=ids[10]; perform public.add_friend('ZZ9901'); perform public.perks(true); perform set_config('t.u',ids[1]::text,true); s:=s||E'\nmes seguinte '||public.perks(false)::text;
  delete from auth.users where id=ids[2]; s:=s||E'\nconvites depois de um apagar: '||(select count(*) from private.invites where inviter=ids[1]);
  raise notice '%',s;
end $t$;
