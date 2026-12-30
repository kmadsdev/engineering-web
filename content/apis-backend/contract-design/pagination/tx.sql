SET lock_timeout = '2s';            -- if this fails, try again: a waiting ALTER stops everybody behind it
BEGIN;                              -- column and trigger together, so that no edit slips in between
ALTER TABLE orders ADD COLUMN tx xid8 NOT NULL DEFAULT pg_current_xact_id();
CREATE FUNCTION renew_tx() RETURNS trigger LANGUAGE plpgsql AS
  $$ BEGIN NEW.tx := pg_current_xact_id(); RETURN NEW; END $$;
CREATE TRIGGER orders_tx BEFORE INSERT OR UPDATE ON orders FOR EACH ROW EXECUTE FUNCTION renew_tx();
COMMIT;
RESET lock_timeout;                 -- a time limit would leave a broken index behind
CREATE INDEX CONCURRENTLY orders_by_tx ON orders (shop_id, tx, id);
