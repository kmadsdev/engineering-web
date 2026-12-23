-- The write path of one message, and the size of its rows. Needs an empty PostgreSQL 17 database.
-- Run: psql -h /tmp/pg-ad07 -qAt -F ' | ' -f tables.sql postgres
create table conversation(id bigint primary key, last_seq bigint not null);
create table seen(device bigint, client_id uuid, seq bigint not null, at timestamptz not null default now(),
                  primary key(device, client_id));
create table mailbox(device bigint, pos bigint, conversation bigint not null, seq bigint not null, sender bigint not null,
                     client_id uuid not null, sender_clock bigint not null, body bytea not null, primary key(device, pos));
create table box(device bigint primary key, last_pos bigint not null);   -- never max(pos)+1: the mailbox is often empty
insert into box values (7, 881);
insert into conversation values (x'7a31'::bigint, 4711);
create function send(p_from bigint, p_cid uuid, p_conv bigint, p_to bigint[], p_clock bigint, p_body bytea)
returns bigint language plpgsql as $$
declare s bigint; d bigint; p bigint;
begin
  select last_seq into s from conversation where id = p_conv for update;       -- one sender at a time
  select seq into s from seen where device = p_from and client_id = p_cid;
  if found then return s; end if;                                              -- a retry gets the old number
  update conversation set last_seq = last_seq + 1 where id = p_conv returning last_seq into s;
  insert into seen values (p_from, p_cid, s);
  foreach d in array p_to loop
    update box set last_pos = last_pos + 1 where device = d returning last_pos into p;
    insert into mailbox values (d, p, p_conv, s, p_from, p_cid, p_clock, p_body);
  end loop;
  return s;
end $$;
\set msg '1, ''3eb0c431-c26a-19d8-f0a2-7b5c4e11d2a7'', x''7a31''::bigint, array[7], 1790000123456, decode(repeat(''ab'',65),''hex'')'
select 'first try, seq', send(:msg);
select 'mailbox', device, pos, seq, client_id, length(body) from mailbox;
delete from mailbox where device = 7 and pos <= 882;
select 'retry after delivery and delete, seq', send(:msg);
select 'rows in the mailbox now', count(*) from mailbox;
insert into seen select 2, gen_random_uuid(), g from generate_series(1, 1000000) g;
insert into mailbox select g % 1000, g, 1, g, 2, gen_random_uuid(), g, decode(repeat('ab', 65), 'hex')
  from generate_series(1000, 1000999) g;
vacuum full seen; vacuum full mailbox;
select 'bytes per row with index: seen', pg_total_relation_size('seen') / 1000001;
select 'bytes per row with index: mailbox', pg_total_relation_size('mailbox') / 1000000;
