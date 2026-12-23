-- One post as it lies on a page of PostgreSQL, and what each of many costs, with indexes that grow post by post. Run: psql -f row.sql   (an empty database, 20 seconds)
\pset footer off
SET client_min_messages = warning;
CREATE EXTENSION pageinspect;
CREATE TABLE one (id bigint, author_id bigint, created_at timestamptz, visibility smallint, body text);
INSERT INTO one VALUES (9120000000000000, 31000042, '2026-12-22 19:59:07+00', 1, 'Fireworks at nine!');
\echo A. one small row
SELECT lp_len AS bytes, t_hoff AS header, encode(t_data, 'hex') AS columns FROM heap_page_items(get_raw_page('one', 0));

\echo B. the order of the columns
CREATE TABLE mixed (visibility smallint, id bigint, lang smallint, author_id bigint, kind smallint, created_at timestamptz);
CREATE TABLE sorted (id bigint, author_id bigint, created_at timestamptz, visibility smallint, lang smallint, kind smallint);
INSERT INTO mixed VALUES (1, 1, 1, 1, 1, now()); INSERT INTO sorted VALUES (1, 1, now(), 1, 1, 1);
SELECT (SELECT lp_len FROM heap_page_items(get_raw_page('mixed', 0))) AS mixed,
       (SELECT lp_len FROM heap_page_items(get_raw_page('sorted', 0))) AS sorted;

\echo C. posts of three sizes, 10,000 each: bytes per post
CREATE TEMP TABLE book (n int GENERATED ALWAYS AS IDENTITY, line text);
\copy book(line) FROM 'posts.txt'
CREATE TEMP TABLE words AS SELECT row_number() OVER () AS n, w FROM (SELECT regexp_split_to_table(translate(line, '“”‘’—', '""''''-'), ' ') AS w FROM book) x;
CREATE FUNCTION prose(seed int, len int) RETURNS text LANGUAGE sql AS   -- words of the book in another order for every post
$$ SELECT rpad(left(string_agg(w, ' ' ORDER BY k), len), len, '.') FROM (SELECT k, (hashint8(seed::bigint * 1000 + k)::bigint + 2147483648) % (SELECT count(*) FROM words) + 1 AS pick
   FROM generate_series(1, len / 4) k) r JOIN words ON words.n = pick $$;
CREATE UNIQUE INDEX ON words(n); ANALYZE words;
CREATE TABLE sizes (name text, raw int, heap bigint, toast bigint, pk bigint, author bigint, search bigint);
CREATE PROCEDURE fill(name text, len int) LANGUAGE plpgsql AS $$
BEGIN
  DROP TABLE IF EXISTS posts;
  CREATE TABLE posts (id bigint PRIMARY KEY, author_id bigint, created_at timestamptz, visibility smallint, body text);
  CREATE INDEX posts_author ON posts (author_id, created_at);
  CREATE INDEX posts_search ON posts USING gin (to_tsvector('english', body));
  INSERT INTO posts SELECT 9120000000000000 + i, 31000000 + hashint4(i) % 50000, '2026-12-22'::timestamptz + i * interval '8.64 s', 1, prose(i, len) FROM generate_series(1, 10000) i;
  PERFORM gin_clean_pending_list('posts_search');
  INSERT INTO sizes SELECT name, 26 + len, pg_relation_size('posts'), pg_table_size('posts') - pg_relation_size('posts'), pg_relation_size('posts_pkey'), pg_relation_size('posts_author'), pg_relation_size('posts_search');
END $$;
CALL fill('small', 100);
CALL fill('2 KB', 1940);
SELECT lp_len AS bytes, count(*) AS on_this_page FROM heap_page_items(get_raw_page('posts', 7)) WHERE lp_len > 0 GROUP BY 1;
CALL fill('2.1 KB', 2100);
SELECT name, raw, heap/10000 AS heap, toast/10000 AS other, pk/10000 AS pkey, author/10000 AS author, search/10000 AS search,
       round((heap+toast+pk+author)/10000.0/raw, 2) AS without_search, round((heap+toast+pk+author+search)/10000.0/raw, 2) AS with_search FROM sizes;
SELECT name, setting FROM pg_settings WHERE name IN ('autovacuum_vacuum_scale_factor', 'block_size', 'server_version');
