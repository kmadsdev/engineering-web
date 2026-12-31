-- days: the same table in days, if the rows are to stay for a while. PostgreSQL 17 or newer
CREATE TABLE outbox_days (LIKE outbox INCLUDING DEFAULTS INCLUDING IDENTITY, PRIMARY KEY (id, created_at)) PARTITION BY RANGE (created_at);
CREATE INDEX ON outbox_days (xid, id);
CREATE TABLE outbox_1230 PARTITION OF outbox_days FOR VALUES FROM ('2026-12-30') TO ('2026-12-31');
CREATE TABLE outbox_1231 PARTITION OF outbox_days FOR VALUES FROM ('2026-12-31') TO ('2027-01-01');
-- drop: lock first, look second, drop third
BEGIN;
SET LOCAL lock_timeout = '1s';                                      -- the shop waits behind this lock: give up soon, try later
LOCK TABLE outbox_days IN ACCESS EXCLUSIVE MODE;                    -- from here on nobody has an unfinished row in it
SELECT count(*) FROM bookmarks b WHERE EXISTS
  (SELECT 1 FROM outbox_1230 o WHERE (o.xid, o.id) > (b.xid, b.id)); -- readers that still need this day. Not 0? ROLLBACK
DROP TABLE outbox_1230;
COMMIT;
