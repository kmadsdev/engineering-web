CREATE TABLE orders (id bigint PRIMARY KEY, total_cents bigint);   -- PRIMARY KEY: no two orders with one number
CREATE TABLE outbox (
  number     bigint GENERATED ALWAYS AS IDENTITY,       -- 1, 2, 3 ... the database counts by itself
  event_id   uuid DEFAULT gen_random_uuid(),            -- a long random number, no two are the same
  order_id   bigint,                                    -- 7001: what the event is about
  type       text,                                      -- order.created
  payload    text                                       -- everything the receiver needs
);

BEGIN;                                                  -- one stroke begins
INSERT INTO orders (id, total_cents) VALUES (7001, 5990);
INSERT INTO outbox (order_id, type, payload)
       VALUES (7001, 'order.created', '{"order": 7001, "total_cents": 5990}');
COMMIT;                                                 -- and ends: both or none
