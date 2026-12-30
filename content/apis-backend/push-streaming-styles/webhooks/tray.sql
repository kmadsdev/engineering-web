-- The tray of Orchard Events in PostgreSQL 17: slips, one row per shop, and four functions
CREATE TABLE deliveries (
  id           bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  event_id     text NOT NULL,
  endpoint_id  int  NOT NULL,
  state        text NOT NULL DEFAULT 'waiting',   -- waiting, sending, delivered, failed
  attempts     int  NOT NULL DEFAULT 0,
  next_at      timestamptz DEFAULT now(),         -- when it's due
  lease_until  timestamptz,                       -- until when a worker may keep it
  heard        text,                              -- 200, 503, "no answer"
  UNIQUE (event_id, endpoint_id)                  -- one slip per event and shop
);
CREATE INDEX due_by_shop ON deliveries (endpoint_id, next_at) WHERE state = 'waiting';
CREATE INDEX leased      ON deliveries (lease_until)          WHERE state = 'sending';

CREATE TABLE lanes (                              -- one row per shop
  endpoint_id  int PRIMARY KEY,
  open         int NOT NULL DEFAULT 0 CHECK (open BETWEEN 0 AND 10),   -- calls at this moment
  next_at      timestamptz                        -- when its first waiting slip is due, empty if none waits
);
CREATE INDEX next_lane ON lanes (next_at) WHERE open < 10;   -- a full shop isn't in this index at all

-- A new slip. The second copy of an event changes nothing.
CREATE FUNCTION add_slip(event text, shop int) RETURNS void LANGUAGE plpgsql AS $$ BEGIN
  INSERT INTO deliveries (event_id, endpoint_id) VALUES (event, shop) ON CONFLICT DO NOTHING;
  IF FOUND THEN INSERT INTO lanes (endpoint_id, next_at) VALUES (shop, now())      -- also for a shop that's new
    ON CONFLICT (endpoint_id) DO UPDATE SET next_at = least(lanes.next_at, now()); END IF;
END $$;

-- First the shop, then its slip. Whoever holds the shop's row is the only one who changes its slips.
CREATE FUNCTION claim() RETURNS SETOF deliveries LANGUAGE plpgsql AS $$ DECLARE shop int; slip deliveries; BEGIN
  SELECT endpoint_id INTO shop FROM lanes WHERE open < 10 AND next_at <= now()
    ORDER BY next_at LIMIT 1 FOR UPDATE SKIP LOCKED;
  IF NOT FOUND THEN RETURN; END IF;
  UPDATE deliveries SET state = 'sending', attempts = attempts + 1, lease_until = now() + interval '20 s'
    WHERE id = (SELECT id FROM deliveries WHERE endpoint_id = shop AND state = 'waiting' AND next_at <= now() ORDER BY next_at LIMIT 1)
    RETURNING * INTO slip;
  UPDATE lanes SET open = open + CASE WHEN slip.id IS NULL THEN 0 ELSE 1 END,
    next_at = (SELECT min(next_at) FROM deliveries WHERE endpoint_id = shop AND state = 'waiting') WHERE endpoint_id = shop;
  IF slip.id IS NOT NULL THEN RETURN NEXT slip; END IF;
END $$;

-- What was heard. again = the pause until the next attempt, or empty: then new_state is the end. False: the slip belongs to somebody else by now.
CREATE FUNCTION finish(slip bigint, attempt int, answer text, new_state text, again interval) RETURNS boolean LANGUAGE plpgsql AS $$ DECLARE shop int; BEGIN
  SELECT endpoint_id INTO shop FROM deliveries WHERE id = slip;
  PERFORM 1 FROM lanes WHERE endpoint_id = shop FOR UPDATE;
  UPDATE deliveries SET state = CASE WHEN again IS NULL THEN new_state ELSE 'waiting' END, heard = answer, next_at = now() + again, lease_until = NULL
    WHERE id = slip AND attempts = attempt AND state = 'sending';
  IF NOT FOUND THEN RETURN false; END IF;
  UPDATE lanes SET open = open - 1, next_at = least(next_at, now() + again) WHERE endpoint_id = shop;
  RETURN true;
END $$;

-- Every few seconds: slips of dead workers go back into the tray, and the shop gets its line back.
CREATE FUNCTION reap() RETURNS int LANGUAGE plpgsql AS $$ DECLARE shop int; n int; total int := 0; BEGIN
  FOR shop IN SELECT DISTINCT endpoint_id FROM deliveries WHERE state = 'sending' AND lease_until < now() ORDER BY 1 LOOP
    PERFORM 1 FROM lanes WHERE endpoint_id = shop FOR UPDATE;
    UPDATE deliveries SET state = 'waiting', next_at = now(), heard = 'worker died', lease_until = NULL
      WHERE endpoint_id = shop AND state = 'sending' AND lease_until < now();
    GET DIAGNOSTICS n = ROW_COUNT;
    UPDATE lanes SET open = open - n, next_at = least(next_at, now()) WHERE endpoint_id = shop AND n > 0;
    total := total + n;
  END LOOP;
  RETURN total;
END $$;
