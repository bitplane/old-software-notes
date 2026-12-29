/* lowmem.so: show a 1990s program a 256 MB machine. MiniCAD 7 asks Windows for free memory, gets a
   number too big for a signed 32-bit integer, and thinks there is none. */
#define _GNU_SOURCE
#include <dlfcn.h>
#include <fcntl.h>
#include <stdarg.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <sys/sysinfo.h>
static const char *fake(const char *p) { const char *f = getenv("LOWMEM_FILE"); return (f && p && !strcmp(p, "/proc/meminfo")) ? f : p; }
int sysinfo(struct sysinfo *i) { int (*r)(struct sysinfo *) = dlsym(RTLD_NEXT, "sysinfo"); int rc = r(i);
  if (!rc) { i->mem_unit = 1; i->totalram = 256UL<<20; i->freeram = 192UL<<20; i->sharedram = 0; i->bufferram = 0; i->totalswap = 256UL<<20; i->freeswap = 256UL<<20; i->totalhigh = i->freehigh = 0; } return rc; }
FILE *fopen(const char *p, const char *m) { FILE *(*r)(const char *, const char *) = dlsym(RTLD_NEXT, "fopen"); return r(fake(p), m); }
FILE *fopen64(const char *p, const char *m) { FILE *(*r)(const char *, const char *) = dlsym(RTLD_NEXT, "fopen64"); return r(fake(p), m); }
int open(const char *p, int fl, ...) { int (*r)(const char *, int, ...) = dlsym(RTLD_NEXT, "open"); va_list a; va_start(a, fl); int m = va_arg(a, int); va_end(a); return r(fake(p), fl, m); }
