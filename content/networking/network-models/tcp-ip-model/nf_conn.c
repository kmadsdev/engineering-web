/* Counts the bytes of a Linux 6.18 conntrack entry for TCP on a 64-bit machine, with NAT, marks,
 * security marks, zones and network namespaces compiled in, without lock debugging. Field order copied from include/net/netfilter/nf_conntrack.h.
 * Compile only: cc -c nf_conn.c -o /dev/null   (a wrong size is a compile error) */
#include <stdint.h>
struct tuple { uint8_t src[16]; uint16_t sport, l3num; uint8_t dst[16]; uint16_t dport; uint8_t proto, dir; };
struct tuple_hash { void *next, **pprev; struct tuple tuple; };
struct tcp_side { uint32_t end, maxend, maxwin, maxack; uint8_t scale, flags; };
struct tcp_track { struct tcp_side seen[2]; uint8_t state, last_dir, retrans, last_index;
                   uint32_t last_seq, last_ack, last_end; uint16_t last_win; uint8_t wscale, flags; };
struct nf_conn {
    uint32_t use, lock, timeout; uint16_t zone_id; uint8_t zone_flags, zone_dir;
    struct tuple_hash hash[2];                  /* one per direction */
    unsigned long status; void *net; void *nat_bysource[2]; void *master;
    uint32_t mark, secmark; void *ext;
    union { struct tcp_track tcp; unsigned long stream_ts; } proto;
};
_Static_assert(sizeof(struct tuple) == 40, "tuple");
_Static_assert(sizeof(struct tcp_track) == 60, "tcp_track");
_Static_assert(sizeof(struct nf_conn) == 248, "nf_conn");
