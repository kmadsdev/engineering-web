CREATE TABLE orders (
  id         bigint PRIMARY KEY,
  shop_id    integer NOT NULL,
  created_at timestamptz(3) NOT NULL,
  status     text NOT NULL,
  total      integer NOT NULL,
  note       text NOT NULL
);
CREATE INDEX orders_by_time ON orders (shop_id, created_at, id);
