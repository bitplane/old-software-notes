/* keepwin.c - redirect all child windows of the Wine desktop (and of the root) into their own pixmaps, so that a
   closing menu doesn't leave a black hole in an OpenGL picture under it (Wine sends no repaint for it).
   gcc -o keepwin keepwin.c -l:libX11.so.6 -l:libXcomposite.so.1 ; DISPLAY=:N keepwin & */
#include <stdio.h>
#include <string.h>
#include <unistd.h>
typedef unsigned long W; typedef void D;
D *XOpenDisplay(char*); W XDefaultRootWindow(D*); int XQueryTree(D*,W,W*,W*,W**,unsigned*); int XFree(void*);
int XFetchName(D*,W,char**); int XSync(D*,int); int XSetErrorHandler(int(*)(D*,void*));
void XCompositeRedirectSubwindows(D*,W,int);
static int e(D*d,void*x){return 0;}
static D *d; static W done;
static void look(W w,int deep){ W r,p,*k=0; unsigned n=0; char *s=0;
  if(XFetchName(d,w,&s)&&s){ if(strstr(s,"cad - ")){ XCompositeRedirectSubwindows(d,w,0); done=w; } XFree(s);}
  if(deep<3&&XQueryTree(d,w,&r,&p,&k,&n)){ for(unsigned i=0;i<n;i++) look(k[i],deep+1); if(k) XFree(k);} }
int main(void){ d=XOpenDisplay(0); if(!d) return 1; XSetErrorHandler(e); for(;;){ look(XDefaultRootWindow(d),0); XSync(d,0); sleep(1);} }
