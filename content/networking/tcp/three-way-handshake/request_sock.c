// Layout of a Linux request socket, copied by hand from the headers of the kernel
// (sock.h, request_sock.h, inet_sock.h, linux/tcp.h, Linux 7.3) with
// IPv6, MPTCP and TCP-AO on. It compiles only if the sizes below are right.
// Run: cc -c request_sock.c
#include <stdint.h>
#include <stddef.h>
typedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;typedef uint64_t u64;typedef _Bool bool;
struct hl{void*a,*b;};
struct timer_list{struct hl entry;unsigned long expires;void*fn;u32 flags;};
struct sock_common{u64 addrpair;u32 hash;u32 portpair;u16 family;u8 state;u8 bits;int bound;struct hl bind;void*prot;void*net;u8 v6d[16],v6s[16];u64 cookie;void*listener;struct hl node;u16 txq,rxq;u32 cpu;u32 ref;u32 rxhash;};
struct request_sock{struct sock_common c;void*dl_next;u16 mss;u8 nr;u8 f;u32 ts_recent;struct timer_list t;void*ops;void*sk;void*saved;u32 secid,peer,timeout;};
struct inet_request_sock{struct request_sock r;u16 f;u32 mark;union{void*o;struct{void*a,*b;};};};
struct tcp_request_sock{struct inet_request_sock r;void*af;u64 snt;bool a,b,c,d;u32 txhash,rcv_isn,snt_isn,ts_off,tv1,tv2,oow,rcv_nxt;u8 tos;bool acc;u8 e;u8 saw;u8 k1,k2;bool ao;};
_Static_assert(offsetof(struct sock_common, ref) == 128, "the kernel's own comment says 128");
_Static_assert(sizeof(struct request_sock) == 232, "generic part");
_Static_assert(sizeof(struct inet_request_sock) == 256, "with addresses and options");
_Static_assert(sizeof(struct tcp_request_sock) == 320, "what one SYN allocates");
