-- The tables of ENG-14.63. Run: psql -f schema.sql (PostgreSQL 17)
DROP TABLE IF EXISTS idempotency_record, payment;
CREATE TABLE idempotency_record (
  account_id    text        NOT NULL,
  key           text        NOT NULL CHECK (length(key) BETWEEN 1 AND 255),
  fingerprint   bytea       NOT NULL,                  -- SHA-256 of method, path and body
  state         text        NOT NULL DEFAULT 'started' CHECK (state IN ('started', 'done')),
  attempt       int         NOT NULL DEFAULT 1,        -- fencing token, +1 at every takeover
  locked_until  timestamptz NOT NULL,                  -- the lease of that attempt
  payment_id    text        NOT NULL,                  -- chosen here, also the bank's reference
  status_code   int,
  response_body text,
  created_at    timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (account_id, key),
  CHECK ((state = 'done') = (status_code IS NOT NULL))
);
CREATE INDEX idempotency_record_created ON idempotency_record (created_at);
CREATE TABLE payment (
  id         text   PRIMARY KEY,
  account_id text   NOT NULL,
  order_id   text   NOT NULL,
  amount     bigint NOT NULL,                          -- cents
  currency   text   NOT NULL,
  status     text   NOT NULL CHECK (status IN ('pending', 'paid', 'declined'))
);
CREATE UNIQUE INDEX payment_one_live ON payment (account_id, order_id)
  WHERE status IN ('pending', 'paid');
