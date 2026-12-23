-- 1 Expand. Give up after a second instead of making everybody wait
SET lock_timeout = '1s';
ALTER TABLE customers ADD COLUMN first_name text, ADD COLUMN last_name text;

-- 2 Program B writes both forms
UPDATE customers SET name = 'Ana Maria Silva', first_name = 'Ana', last_name = 'Maria Silva' WHERE id = 88213;

-- 3 Fill the old rows. This is one group of 5,000 numbers. A loop runs it for each group, each as its own transaction
UPDATE customers SET first_name = split_part(name, ' ', 1), last_name = substr(name, length(split_part(name, ' ', 1)) + 2)
 WHERE id >= 85001 AND id < 90001 AND rtrim(first_name || ' ' || last_name) IS DISTINCT FROM rtrim(name);
-- An index on name needs a partner on the new columns. Its build waits for older transactions, so it runs without the limit
SET lock_timeout = 0;
CREATE INDEX CONCURRENTLY customers_by_last_name ON customers (last_name, first_name);
-- The gate before step 4: this has to be 0
SELECT count(*) AS differ FROM customers
 WHERE rtrim(first_name || ' ' || last_name) IS DISTINCT FROM rtrim(name);

-- 4 Program C reads the new form and still writes both
SELECT first_name, last_name FROM customers WHERE id = 88213;

-- 5 Program D knows only the new form. First the old column has to allow empty. A new day is a new session, so set the limit again
SET lock_timeout = '1s';
ALTER TABLE customers ALTER COLUMN name DROP NOT NULL;
INSERT INTO customers (id, first_name, last_name) VALUES (88214, 'Rui', 'Costa');

-- 6 Contract
SET lock_timeout = '1s';
ALTER TABLE customers DROP COLUMN name;
