/* clock.so - give the programs in the box a fixed neutral day (1 June 2006, noon at start) instead of today.
   gcc -shared -fPIC -O2 -o clock.so clock.c -ldl ;  LD_PRELOAD=clock.so CLOCK_SHIFT=seconds */
#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdlib.h>
#include <time.h>
#include <sys/time.h>
static int (*cg)(clockid_t, struct timespec *);
static long shift;
__attribute__((constructor)) static void init(void)
{ char *e = getenv("CLOCK_SHIFT"); shift = e ? atol(e) : 0; if (!cg) cg = dlsym(RTLD_NEXT, "clock_gettime"); }
int clock_gettime(clockid_t c, struct timespec *t)
{ if (!cg) cg = dlsym(RTLD_NEXT, "clock_gettime"); int r = cg(c, t); if (!r && (c == CLOCK_REALTIME || c == CLOCK_REALTIME_COARSE)) t->tv_sec -= shift; return r; }
int gettimeofday(struct timeval *restrict t, void *restrict z)
{ struct timespec s; clock_gettime(CLOCK_REALTIME, &s); t->tv_sec = s.tv_sec; t->tv_usec = s.tv_nsec / 1000; return 0; }
time_t time(time_t *t) { struct timespec s; clock_gettime(CLOCK_REALTIME, &s); if (t) *t = s.tv_sec; return s.tv_sec; }
