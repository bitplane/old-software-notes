/* cb.exe - read and set the combo boxes of the running program.
   cb list OUT          every visible combo: id, position, enabled, selection, items
   cb state OUT         one line per combo: id position enabled selection
   cb set ID INDEX      choose item INDEX (0-based) in combo ID of the active drawing, as a user would */
#include <windows.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static FILE *out; static int mode, wantid, wantidx;
static HWND found;
static void item(HWND h,int i,char*s,int len){
  WCHAR w[512]={0}; SendMessageW(h,CB_GETLBTEXT,i,(LPARAM)w);
  WideCharToMultiByte(CP_UTF8,0,w,-1,s,len,0,0);
}
static BOOL CALLBACK child(HWND h, LPARAM p){
  char cls[64]; GetClassNameA(h,cls,sizeof cls);
  if(_stricmp(cls,"ComboBox") || !IsWindowVisible(h)) return TRUE;
  int id=GetDlgCtrlID(h); RECT r; GetWindowRect(h,&r);
  int n=SendMessageA(h,CB_GETCOUNT,0,0), sel=SendMessageA(h,CB_GETCURSEL,0,0);
  if(mode==2){ if(id==wantid) found=h; return TRUE; }
  char s[512]=""; if(sel>=0) item(h,sel,s,sizeof s);
  fprintf(out,"id=%d x=%ld y=%ld w=%ld %s sel=%d '%s' n=%d\n",id,r.left,r.top,r.right-r.left,IsWindowEnabled(h)?"on":"OFF",sel,s,n);
  if(mode==0) for(int i=0;i<n;i++){ s[0]=0; item(h,i,s,sizeof s); fprintf(out,"   %d %s\n",i,s); }
  return TRUE;
}
static BOOL CALLBACK dump(HWND h, LPARAM p){
  char cls[64],t[200]=""; GetClassNameA(h,cls,sizeof cls); GetWindowTextA(h,t,sizeof t); RECT r; GetWindowRect(h,&r);
  fprintf(out,"%p parent=%p id=%d '%s' '%s' vis=%d %ld,%ld %ldx%ld\n",h,GetParent(h),GetDlgCtrlID(h),cls,t,IsWindowVisible(h),r.left,r.top,r.right-r.left,r.bottom-r.top);
  return TRUE;
}
static BOOL CALLBACK dumptop(HWND h, LPARAM p){ dump(h,0); EnumChildWindows(h,dump,0); return TRUE; }
/* Borland OWL: the drawing window is class ...-GDESIGNER (or similar); the first in Z order is the front one */
static HWND front;
static BOOL CALLBACK find(HWND h, LPARAM p){
  char cls[80]; GetClassNameA(h,cls,sizeof cls);
  if(!front && IsWindowVisible(h) && strstr(cls,"TOwlWind-NODC-G")) front=h;
  return TRUE;
}
static BOOL CALLBACK top(HWND h, LPARAM p){ EnumChildWindows(h,find,0); return TRUE; }
static BOOL CALLBACK dlgkid(HWND h, LPARAM p){
  if(!IsWindowVisible(h)) return TRUE; char cls[64]; GetClassNameA(h,cls,sizeof cls); WCHAR w[1024]={0}; char s[2048]="";
  if(!_stricmp(cls,"ScrollBar")) return TRUE;
  SendMessageW(h,WM_GETTEXT,1023,(LPARAM)w); WideCharToMultiByte(CP_UTF8,0,w,-1,s,sizeof s,0,0);
  if(s[0]) fprintf(out,"   [%s%s] %s\n",cls,IsWindowEnabled(h)?"":" OFF",s);
  return TRUE;
}
/* every visible popup that is not the main window: dialogs and message boxes with their texts */
static BOOL CALLBACK dlg(HWND h, LPARAM p){
  if(!IsWindowVisible(h)) return TRUE; char cls[80],t[200]=""; GetClassNameA(h,cls,sizeof cls); GetWindowTextA(h,t,sizeof t);
  if(strstr(cls,"TOwlDesk")||strstr(cls,"Tray")||strstr(cls,"ComboLBox")||strstr(cls,"Console")) return TRUE;
  fprintf(out,"DIALOG '%s' '%s'\n",cls,t); EnumChildWindows(h,dlgkid,0); return TRUE;
}
int main(int argc,char**argv){
  if(argc<3) return 2;
  if(!strcmp(argv[1],"set")){ mode=2; wantid=atoi(argv[2]); wantidx=atoi(argv[3]); }
  else { mode=!strcmp(argv[1],"state"); out=fopen(argv[2],"w"); }
  if(!strcmp(argv[1],"tree")){ EnumWindows(dumptop,0); fputs("END\n",out); fclose(out); return 0; }
  if(!strcmp(argv[1],"dlg")){ EnumWindows(dlg,0); fputs("END\n",out); fclose(out); return 0; }
  EnumWindows(top,0);
  if(front){ char t[200]; GetWindowTextA(front,t,sizeof t); if(mode!=2) fprintf(out,"window '%s'\n",t); EnumChildWindows(front,child,0); }
  if(!strcmp(argv[1],"max")){ if(front) PostMessageA(front,WM_SYSCOMMAND,SC_MAXIMIZE,0); fputs("END\n",out); fclose(out); return 0; }
  if(mode==2){
    if(!found) return 1;
    if(!IsWindowEnabled(found)) return 3;
    if(SendMessageA(found,CB_SETCURSEL,wantidx,0)==CB_ERR) return 4;
    PostMessageA(GetParent(found),WM_COMMAND,MAKEWPARAM(wantid,CBN_SELCHANGE),(LPARAM)found);
  } else { fputs("END\n",out); fclose(out); }
  return 0;
}
