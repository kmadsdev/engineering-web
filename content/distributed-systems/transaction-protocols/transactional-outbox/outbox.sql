-- table: PostgreSQL 13 or newer
CREATE TABLE orders (id bigint PRIMARY KEY, total_cents bigint, version int NOT NULL);
CREATE TABLE outbox (
  id             bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,   -- the order of drawing, not of committing
  xid            xid8        NOT NULL DEFAULT pg_current_xact_id(), -- which transaction wrote it
  event_id       uuid        NOT NULL DEFAULT gen_random_uuid(),    -- the receiver recognizes a copy by it
  aggregate_type text        NOT NULL,                              -- 'order': which topic it goes to
  aggregate_id   text        NOT NULL,                              -- '7001': the key, for the order of its events
  version        int         NOT NULL,                              -- 1, 2, 3 ... for this one order
  type           text        NOT NULL,                              -- 'order.created'
  payload        jsonb       NOT NULL,
  trace          text,                                              -- which request it came from
  created_at     timestamptz NOT NULL DEFAULT now()                 -- start of the transaction
);
CREATE INDEX ON outbox (xid, id);                                   -- only for readers with a bookmark
CREATE TABLE bookmarks (reader text PRIMARY KEY, xid xid8 NOT NULL, id bigint NOT NULL);
INSERT INTO bookmarks VALUES ('statistics', '0', 0);                -- one row per reader, or it reads nothing

-- shop: first the order's own row, then the event
BEGIN;
INSERT INTO orders (id, total_cents, version) VALUES (7001, 5990, 1);
INSERT INTO outbox (aggregate_type, aggregate_id, version, type, payload)
VALUES ('order', '7001', 1, 'order.created', '{"order": 7001, "total_cents": 5990}');
COMMIT;

-- take: a relay that deletes, for lane 0 of 2. The other one writes 1 in both places
BEGIN;
SELECT pg_try_advisory_xact_lock(73, 0);                            -- 'f': this lane has a relay already, ROLLBACK
SELECT id, event_id, aggregate_type, aggregate_id, version, type, payload, trace FROM outbox
WHERE abs(mod(hashtext(aggregate_id), 2)) = 0 ORDER BY id LIMIT 100;
-- send: hand all rows to the broker here and wait for its yes to every one of them
DELETE FROM outbox WHERE id = ANY ($1);                             -- exactly the ids that were sent
COMMIT;                                                             -- 100 rows? Look again at once. Fewer? Wait 100 ms

-- follow: a reader with a bookmark. The rows stay for others
SELECT xid, id, event_id, aggregate_type, aggregate_id, version, type, payload, trace FROM outbox
WHERE (xid, id) > ((SELECT xid FROM bookmarks WHERE reader = 'statistics'), (SELECT id FROM bookmarks WHERE reader = 'statistics'))
  AND xid < pg_snapshot_xmin(pg_current_snapshot())                 -- nothing older is still open
ORDER BY xid, id LIMIT 100;
-- keep: after the work, xid and id of the last row
UPDATE bookmarks SET xid = $1, id = $2 WHERE reader = 'statistics';

-- alarm: for the relay that deletes. Seconds that the oldest event has been waiting, 0 if there's none
SELECT coalesce(round(extract(epoch FROM clock_timestamp() - min(created_at))), 0) FROM outbox;
-- behind: the same for the reader with a bookmark
SELECT coalesce(round(extract(epoch FROM clock_timestamp() - min(created_at))), 0) FROM outbox
WHERE (xid, id) > ((SELECT xid FROM bookmarks WHERE reader = 'statistics'), (SELECT id FROM bookmarks WHERE reader = 'statistics'));
