-- The way of one message through the tables, and the size of the rows. Needs an empty PostgreSQL 17 database.
-- Run: psql -h /tmp/pg-ad07 -qAt -F ' | ' -f tables.sql postgres
-- 1. The shard of the conversation. All of this is one commit, and after it Ana gets her tick.
create table conversation(id bigint primary key, last_seq bigint not null);
create table seen(device bigint, client_id uuid, seq bigint not null, at timestamptz not null default now(),
                  primary key(device, client_id));
create table post(conversation bigint, seq bigint, sender bigint not null, client_id uuid not null, sender_clock bigint not null,
                  body bytea not null, still_to bigint[] not null, primary key(conversation, seq));   -- a row = not handed out yet
-- 2. The shard of the device. It belongs to Rui's phone, with the messages of all his conversations.
create table box(device bigint primary key, last_pos bigint not null);   -- never max(pos)+1: the mailbox is often empty
create table mailbox(device bigint, pos bigint, conversation bigint not null, seq bigint not null, sender bigint not null,
                     client_id uuid not null, sender_clock bigint not null, body bytea not null, primary key(device, pos),
                     unique(device, conversation, seq));                  -- refuses a second copy while the first one waits
create table receipt(to_device bigint, conversation bigint, delivered_up_to bigint, primary key(to_device, conversation));
                                                                         -- written with the delete, then brought to Ana's mailbox
insert into box values (7, 881);
insert into conversation values (x'7a31'::bigint, 4711);

create function send(p_from bigint, p_cid uuid, p_conv bigint, p_to bigint[], p_clock bigint, p_body bytea)
returns bigint language plpgsql as $$
declare s bigint;
begin
  perform 1 from conversation where id = p_conv for update;                    -- one sender at a time
  select seq into s from seen where device = p_from and client_id = p_cid;
  if found then return s; end if;                                              -- a retry gets the old number
  update conversation set last_seq = last_seq + 1 where id = p_conv returning last_seq into s;
  insert into seen values (p_from, p_cid, s);
  insert into post values (p_conv, s, p_from, p_cid, p_clock, p_body, p_to);
  return s;
end $$;

create function hand_out(m post) returns void language plpgsql as $$
declare d bigint; p bigint;
begin
  foreach d in array m.still_to loop
    update box set last_pos = last_pos + 1 where device = d returning last_pos into p;
    insert into mailbox values (d, p, m.conversation, m.seq, m.sender, m.client_id, m.sender_clock, m.body)
      on conflict (device, conversation, seq) do nothing;                      -- costs a position, which hurts nobody
  end loop;
end $$;
\set msg '1, ''3eb0c431-c26a-19d8-f0a2-7b5c4e11d2a7'', x''7a31''::bigint, array[7], 1790000123456, decode(repeat(''ab'',65),''hex'')'
select 'first try, seq', send(:msg);
select 'posts that wait to be handed out', count(*) from post;
select hand_out(post) from post \g /dev/null
select hand_out(post) from post \g /dev/null
delete from post;
select 'handed out twice, mailbox', device, pos, seq, client_id, length(body) from mailbox;
delete from mailbox where device = 7 and pos <= 882;
select 'retry after delivery and delete, seq', send(:msg);
select 'posts', (select count(*) from post), 'rows in the mailbox', (select count(*) from mailbox);
insert into seen select 1000 + g % 100000, gen_random_uuid(), g from generate_series(1, 1000000) g;
insert into mailbox select g % 1000, g, g::bigint * 7919 % 300000, g, 2, gen_random_uuid(), g, decode(repeat('ab', 65), 'hex')
  from generate_series(1000, 1000999) g;
select 'bytes per row, index grown row by row: seen', pg_total_relation_size('seen') / 1000001;
select 'bytes per row, index grown row by row: mailbox', pg_total_relation_size('mailbox') / 1000000;
vacuum full seen; vacuum full mailbox;
select 'bytes per row, freshly packed: seen', pg_total_relation_size('seen') / 1000001;
select 'bytes per row, freshly packed: mailbox', pg_total_relation_size('mailbox') / 1000000;
-- 3. For groups: the text lies in one place, and the mailbox holds only a pointer.
create table pointer(device bigint, pos bigint, conversation bigint not null, seq bigint not null, primary key(device, pos),
                     unique(device, conversation, seq));
insert into pointer select g % 1000, g, g::bigint * 7919 % 300000, g from generate_series(1000, 1000999) g;
select 'bytes per row, index grown row by row: pointer', pg_total_relation_size('pointer') / 1000000;
