-- The zoo as a table in PostgreSQL 17, without and with a circle, and the deepest JSON. psql -f limits.sql (in an empty test database)
create table person(id int primary key, name text, boss int);
insert into person values (1,'Nadia',null),(2,'Bruno',1),(3,'Rosa',1),(4,'Greta',1),(5,'Pia',2),(6,'Otto',2),(7,'Tim',3);
with recursive team as (select id, name, 1 as level from person where name = 'Nadia'
  union all select p.id, p.name, t.level + 1 from person p join team t on p.boss = t.id) select * from team;
update person set boss = 7 where name = 'Nadia';          -- Tim asks the director
set statement_timeout = '500ms';
with recursive team as (select id, name from person where name = 'Nadia'
  union all select p.id, p.name from person p join team t on p.boss = t.id) select count(*) from team;
with recursive team as (select id, name from person where name = 'Nadia'
  union all select p.id, p.name from person p join team t on p.boss = t.id)
  cycle id set again using path select name, again, path from team;
with recursive team as (select id, name from person where name = 'Nadia'
  union select p.id, p.name from person p join team t on p.boss = t.id) select count(*) from team;
with recursive team as (select id, name, 1 as level from person where name = 'Nadia'
  union select p.id, p.name, t.level + 1 from person p join team t on p.boss = t.id) select count(*) from team;
set statement_timeout = 0;
show max_stack_depth;
do $$ declare low int := 1; high int := 1000000; middle int; begin
  while high - low > 1 loop middle := (low + high) / 2;
    begin perform (repeat('[', middle) || repeat(']', middle))::json; low := middle; exception when statement_too_complex then high := middle; end;
  end loop; raise notice 'deepest json: %', low; end $$;
select (repeat('[', 100000) || repeat(']', 100000))::json is null;
