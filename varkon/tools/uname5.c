/* uname5.so - for the 1997 program in its box: answer uname() with neutral names, since Varkon writes them into every file it saves.
   gcc -m32 -shared -nostdlib -fPIC -O1 -fno-stack-protector -Wl,--hash-style=sysv -o uname5.so uname5.c */
struct u { char sys[65],node[65],rel[65],ver[65],mach[65],dom[65]; };
static void put(char *d,const char *s){ while((*d++=*s++)); }
int uname(struct u *n){ put(n->sys,"Linux"); put(n->node,"localhost"); put(n->rel,"2.0.33"); put(n->ver,"#1"); put(n->mach,"i586"); return 0; }
int __uname(struct u *n){ return uname(n); }
