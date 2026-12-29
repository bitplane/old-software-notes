/* feed.c - LD_PRELOAD for Hatari: mouse and keyboard come from a file, by number of the emulated picture, not from the computer's clock.
   So a run comes out the same every time, however busy the computer is. gcc -shared -fPIC -o feed.so feed.c
   FEED_EVENTS: lines "FRAME m DX DY", "FRAME b BUTTON 0|1", "FRAME k KEYSYM SCANCODE MOD 0|1", "FRAME q", in order. FEED_LOG: counts. */
#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef union { uint32_t type;
 struct { uint32_t type,ts,win,which,state; int32_t x,y,xrel,yrel; } motion;
 struct { uint32_t type,ts,win,which; uint8_t button,state,clicks,pad; int32_t x,y; } button;
 struct { uint32_t type,ts,win; uint8_t state,repeat,p2,p3; int32_t scancode,sym; uint16_t mod; uint32_t unused; } key;
 uint8_t pad[56]; } Ev;
static FILE *f; static long frame=-1; static int have; static long at; static char kind; static int a,b,c,d;
static void next(void){ char l[200]; have=0; while(f&&fgets(l,200,f)){ a=b=c=d=0; if(sscanf(l,"%ld %c %d %d %d %d",&at,&kind,&a,&b,&c,&d)>=2){have=1;return;} } }
static long pics=0, polls=0; static FILE *lg;
void *png_create_write_struct(const char*v,void*a1,void*b1,void*c1){ static void*(*r)(const char*,void*,void*,void*); if(!r) r=dlsym(RTLD_NEXT,"png_create_write_struct"); pics++; return r(v,a1,b1,c1); }
static int last=0;
int SDL_PollEvent(Ev *e){
  if(!f){ f=fopen(getenv("FEED_EVENTS"),"r"); next(); }
  polls++; frame=pics;          /* pictures written to the AVI so far */
  if(getenv("FEED_LOG")){ if(!lg) lg=fopen(getenv("FEED_LOG"),"w"); fprintf(lg,"%ld %ld %d\n",polls,pics,have&&at<=frame); }
  if(have && at<=frame){
    memset(e,0,56);
    if(kind=='m'){ e->type=0x400; e->motion.win=1; e->motion.xrel=a; e->motion.yrel=b; e->motion.x=320; e->motion.y=200; }
    else if(kind=='b'){ e->type=b?0x401:0x402; e->button.button=a; e->button.state=b; e->button.clicks=1; e->button.x=320; e->button.y=200; }
    else if(kind=='k'){ e->type=d?0x300:0x301; e->key.state=d; e->key.sym=a; e->key.scancode=b; e->key.mod=c; }
    else if(kind=='q'){ e->type=0x100; }
    next(); last=(kind=='x'); 
    last=getenv("FEED_CONT")?1:0;
    return 1; }
  last=0; return 0; }
