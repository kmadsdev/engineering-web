# Slow motion: click 5,440 of partition 17 from the app to three readers. The times are the set values of the reference tables.
LINGER, WAY, ZONE, APPEND = 5.0, 0.5, 0.3, 0.05         # ms: wait for company, client to broker, broker to broker, one append


def events():
    t = 0.0
    yield t, "a collector puts the click into its open batch for partition 17"
    t += LINGER
    yield t, "5 ms are over: the batch leaves, in one request with those of the broker's other partitions"
    t += WAY
    yield t, "broker 6 has the request. A network thread hands it to a request handler"
    t += APPEND
    yield t, "the batch is in memory, at the end of the file. Its first number: 5,440"
    yield t, "the fetches of brokers 1 and 2 were waiting: both are answered with the same bytes"
    t += ZONE + APPEND
    yield t, "brokers 1 and 2 have appended it"
    t += ZONE
    yield t, "their next fetch asks from 5,441 on: so both have 5,440. The high watermark moves"
    yield t, "two answers leave: the thank-you to the collector, and the click to fraud, whose fetch was waiting"
    t += WAY
    yield t, "fraud has the click, the collector knows that it's safe"


if __name__ == "__main__":
    for t, what in events():
        print(f"{t:6.2f} ms | {what}")
    print("  500 ms | search has it at the latest: its fetch waits up to 500 ms for a larger lot")
    print("    20 h | report reads the day. Memory holds the last 2.4 hours, so this comes from the disk")
    assert abs(t - (5 + 0.5 + 0.05 + 0.3 + 0.05 + 0.3 + 0.5)) < 1e-9
