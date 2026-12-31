/* Counts the bytes of a Linux 6.18 entry of the balancer IPVS on a 64-bit machine without lock debugging
 * (the structure itself has no #ifdef).
 * Field order copied from include/net/ip_vs.h, timer_list from include/linux/timer_types.h.
 * Compile only: cc -c ip_vs_conn.c -o /dev/null   (a wrong size is a compile error) */
#include <stdint.h>
struct two { void *a, *b; };                                        /* list node, rcu head: two pointers */
struct timer { struct two entry; unsigned long expires; void *function; uint32_t flags; };
struct seq { uint32_t init_seq, delta, previous_delta; };
struct ip_vs_conn {
    struct two c_list;
    uint16_t cport, dport, vport, af;
    uint8_t caddr[16], vaddr[16], daddr[16];                        /* client, virtual, real server */
    uint32_t flags; uint16_t protocol, daf; void *ipvs;
    uint32_t refcnt; struct timer timer; unsigned long timeout;
    uint32_t lock; uint16_t state, old_state; uint32_t fwmark; unsigned long sync_endtime;
    void *control; uint32_t n_control; void *dest; uint32_t in_pkts;
    void *packet_xmit, *app, *app_data; struct seq in_seq, out_seq;
    void *pe, *pe_data; uint8_t pe_data_len; struct two rcu_head;
};
_Static_assert(sizeof(struct timer) == 40, "timer");
_Static_assert(sizeof(struct ip_vs_conn) == 288, "ip_vs_conn");
