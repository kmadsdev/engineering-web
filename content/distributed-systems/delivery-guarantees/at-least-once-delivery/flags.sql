-- The statements of Safe Consumers, to try out. Run: psql -f flags.sql in an EMPTY PostgreSQL database.
CREATE TABLE stock (product text PRIMARY KEY, qty int NOT NULL);
CREATE TABLE product_page (product text PRIMARY KEY, left_in_stock int NOT NULL, version int NOT NULL);
CREATE TABLE done (event text PRIMARY KEY, saved_at timestamptz NOT NULL DEFAULT now());
INSERT INTO stock VALUES ('kettle', 42);
PREPARE take (text, text) AS
WITH new AS (INSERT INTO done (event) VALUES ($1) ON CONFLICT DO NOTHING RETURNING 1),
     taken AS (UPDATE stock SET qty = qty - 1 WHERE product = $2 AND EXISTS (SELECT 1 FROM new) RETURNING 1)
SELECT (SELECT count(*) FROM new) AS flag, (SELECT count(*) FROM taken) AS kettle;
EXECUTE take ('order 7001 placed', 'kettle');   -- 1, 1
EXECUTE take ('order 7001 placed', 'kettle');   -- 0, 0: a copy
EXECUTE take ('order 7003 placed', 'ghost');    -- 1, 0: no such product, so roll back
SELECT qty FROM stock;                          -- 41
-- How large is a flag? One million, first in sequence, then in random order. Bytes per flag, index included
TRUNCATE done;
INSERT INTO done (event) SELECT 'order ' || 7000000 + i || ' placed' FROM generate_series(1, 1000000) i;
SELECT pg_total_relation_size('done') / 1000000 AS bytes_per_flag;
TRUNCATE done;
INSERT INTO done (event) SELECT 'order ' || 7000000 + i || ' placed' FROM generate_series(1, 1000000) i ORDER BY random();
SELECT pg_total_relation_size('done') / 1000000 AS bytes_per_flag;
