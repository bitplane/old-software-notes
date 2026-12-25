/* keepback.c - LD_PRELOAD for Wine on a hidden X display: a swap copies the back buffer to the front and
   leaves it as it was (what Windows calls PFD_SWAP_COPY). KOMPAS swaps again without drawing when a menu closes.
   gcc -shared -fPIC -o keepback.so keepback.c -ldl */
#define _GNU_SOURCE
#include <dlfcn.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
typedef void *(*sym_t)(void*,const char*); typedef void (*fn)(void);
static sym_t real; static fn (*gpa)(const unsigned char*);
typedef void (*F4)(int); typedef unsigned char (*Q)(int); typedef void (*G)(int,int*);
static void swap(void *d, unsigned long w){
  static void (*rs)(void*,unsigned long); static int (*q)(void*,unsigned long,int,unsigned*); static F4 rb,db,en,dis; static G gi; static Q isen;
  static void (*blit)(int,int,int,int,int,int,int,int,int,int); static void (*fl)(void); static void (*cm)(int,int,int,int); static void (*gb)(int,unsigned char*);
#define P(v,n) v=(void*)gpa((void*)n)
  if(!rs){ P(rs,"glXSwapBuffers"); P(q,"glXQueryDrawable"); P(rb,"glReadBuffer"); P(db,"glDrawBuffer"); P(en,"glEnable"); P(dis,"glDisable");
    P(gi,"glGetIntegerv"); P(isen,"glIsEnabled"); P(blit,"glBlitFramebuffer"); P(fl,"glFlush"); P(cm,"glColorMask"); P(gb,"glGetBooleanv"); }
  unsigned a=0,b=0; int r,e,s; unsigned char m[4]; q(d,w,0x801D,&a); q(d,w,0x801E,&b);
  if(!a||!b){ rs(d,w); return; }
  gi(0x0C01,&e); gi(0x0C02,&r); s=isen(0x0C11); gb(0x0C23,m);
  if(getenv("KBLOG")){ static void (*rp)(int,int,int,int,int,int,void*); P(rp,"glReadPixels"); unsigned char p[4]={9,9,9,9},c[4]={9,9,9,9}; rb(0x0405); rp(a/2,b/2,1,1,0x1908,0x1401,p); rp(5,5,1,1,0x1908,0x1401,c); fprintf(stderr,"SWAP %lx %ux%u draw %x read %x sc %d back mid %d,%d,%d corner %d,%d,%d\n",w,a,b,e,r,s,p[0],p[1],p[2],c[0],c[1],c[2]); }
  dis(0x0C11); cm(1,1,1,1); rb(0x0405); db(0x0404); blit(0,0,a,b,0,0,a,b,0x4000,0x2600); fl();
  rb(r); db(e); cm(m[0],m[1],m[2],m[3]); if(s) en(0x0C11);
}
static fn mygpa(const unsigned char *n){ return strcmp((const char*)n,"glXSwapBuffers")?gpa(n):(fn)swap; }
void *dlsym(void *h,const char *n){
  if(!real) real=(sym_t)dlvsym(RTLD_NEXT,"dlsym","GLIBC_2.2.5");
  void *p=real(h,n);
  if(p&&(!strcmp(n,"glXGetProcAddressARB")||!strcmp(n,"glXGetProcAddress"))){ gpa=p; return (void*)mygpa; }
  if(p&&gpa&&!strcmp(n,"glXSwapBuffers")) return (void*)swap;
  return p; }
