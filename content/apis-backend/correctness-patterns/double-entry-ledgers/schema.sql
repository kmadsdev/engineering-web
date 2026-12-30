-- The ledger of the page, PostgreSQL 17. Positive = debit, negative = credit, in minor units.
DROP TABLE IF EXISTS entry, txn, account, balance_delta CASCADE;
CREATE TABLE account (
  id       bigint PRIMARY KEY,
  name     text   NOT NULL,
  currency char(3) NOT NULL,
  balance  bigint NOT NULL DEFAULT 0,              -- sum of its entries, kept ready
  max_balance bigint,                              -- 0 for a debt that may not turn into a claim
  CHECK (balance <= max_balance),
  UNIQUE (id, currency));
CREATE TABLE txn (
  id             bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  business_key   text   NOT NULL UNIQUE,           -- 'pay_3K8D2WQ7/capture'
  effective_date date   NOT NULL,                  -- when it happened
  posted_at      timestamptz NOT NULL DEFAULT now(), -- when it was written
  reverses       bigint UNIQUE REFERENCES txn);    -- a mistake is reversed once
CREATE TABLE entry (
  txn_id     bigint NOT NULL REFERENCES txn,
  line       smallint NOT NULL,
  account_id bigint NOT NULL,
  currency   char(3) NOT NULL,
  amount     bigint NOT NULL CHECK (amount <> 0),
  PRIMARY KEY (txn_id, line),
  FOREIGN KEY (account_id, currency) REFERENCES account (id, currency));
CREATE INDEX ON entry (account_id, txn_id);
CREATE TABLE balance_delta (account_id bigint NOT NULL, amount bigint NOT NULL);

CREATE FUNCTION must_balance() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE bad record; BEGIN
  SELECT txn_id, currency, sum(amount) AS rest INTO bad
    FROM new_rows GROUP BY txn_id, currency HAVING sum(amount) <> 0 LIMIT 1;
  IF FOUND THEN RAISE EXCEPTION 'transaction % is off by % %', bad.txn_id, bad.rest, bad.currency; END IF;
  RETURN NULL;
END $$;
CREATE TRIGGER balanced AFTER INSERT ON entry REFERENCING NEW TABLE AS new_rows
  FOR EACH STATEMENT EXECUTE FUNCTION must_balance();

CREATE FUNCTION must_be_new() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE old bigint; BEGIN
  SELECT t.id INTO old FROM new_rows n JOIN txn t ON t.id = n.txn_id WHERE t.posted_at <> now() LIMIT 1;
  IF FOUND THEN RAISE EXCEPTION 'transaction % is finished, entries come only with a new one', old; END IF;
  RETURN NULL;
END $$;
CREATE TRIGGER only_new AFTER INSERT ON entry REFERENCING NEW TABLE AS new_rows
  FOR EACH STATEMENT EXECUTE FUNCTION must_be_new();
