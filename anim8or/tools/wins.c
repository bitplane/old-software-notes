/* wins.exe [menu|win] : list the menus, or all windows and controls, of the running programs (read only) */
#include <windows.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
static int wantmenu;
static void menu(HMENU m, int depth){ int i,n=GetMenuItemCount(m); for(i=0;i<n;i++){ char s[256]=""; HMENU sub=GetSubMenu(m,i); UINT st=GetMenuState(m,i,MF_BYPOSITION);
  GetMenuStringA(m,i,s,255,MF_BYPOSITION); if(!s[0]) strcpy(s,"---"); printf("%*s%s",depth*2,"",s);
  if(sub){ printf(" >\n"); menu(sub,depth+1); } else printf("  (%u)%s%s\n",GetMenuItemID(m,i),(st&MF_CHECKED)?" [checked]":"",(st&(MF_GRAYED|MF_DISABLED))?" [grey]":""); } }
static BOOL CALLBACK child(HWND h, LPARAM l){ char c[64],t[256]=""; RECT r; if(!IsWindowVisible(h)) return TRUE; GetClassNameA(h,c,63); SendMessageA(h,WM_GETTEXT,255,(LPARAM)t); GetWindowRect(h,&r);
  printf("  %s id=%d '%s' @%ld,%ld %ldx%ld",c,GetDlgCtrlID(h),t,(long)(r.left+r.right)/2,(long)(r.top+r.bottom)/2,(long)(r.right-r.left),(long)(r.bottom-r.top));
  if(!_stricmp(c,"Button") && SendMessageA(h,BM_GETCHECK,0,0)) printf(" CHECKED"); if(!IsWindowEnabled(h)) printf(" off");
  if(!_stricmp(c,"ComboBox")||!_stricmp(c,"ListBox")){ int lb=!_stricmp(c,"ListBox"),i,n=SendMessageA(h,lb?LB_GETCOUNT:CB_GETCOUNT,0,0); printf(" [");
    for(i=0;i<n&&i<40;i++){ char s[256]=""; SendMessageA(h,lb?LB_GETTEXT:CB_GETLBTEXT,i,(LPARAM)s); printf("%s|",s);} printf("]"); }
  printf("\n"); return TRUE; }
static BOOL CALLBACK top(HWND h, LPARAM l){ char c[64],t[256]=""; RECT r; if(!IsWindowVisible(h)) return TRUE; GetClassNameA(h,c,63); GetWindowTextA(h,t,255); GetWindowRect(h,&r);
  if(!strcmp(c,"#32769")||!strcmp(c,"IME")||!strcmp(c,"Shell_TrayWnd")) return TRUE;
  printf("WINDOW %s '%s' @%ld,%ld %ldx%ld\n",c,t,(long)r.left,(long)r.top,(long)(r.right-r.left),(long)(r.bottom-r.top));
  if(wantmenu){ if(GetMenu(h)) menu(GetMenu(h),1); } else EnumChildWindows(h,child,0); return TRUE; }
static HWND app; static BOOL CALLBACK findapp(HWND h,LPARAM l){ char c[64]; GetClassNameA(h,c,63); if(!strcmp(c,"Anim8or")){app=h; return FALSE;} return TRUE; }
static HWND dlg; static BOOL CALLBACK finddlg(HWND h,LPARAM l){ char c[64]; GetClassNameA(h,c,63); if(!strcmp(c,"#32770")&&IsWindowVisible(h)){dlg=h; return FALSE;} return TRUE; }
static BOOL CALLBACK dk(HWND h, LPARAM l){ char c[64],t[256]=""; RECT r; if(!IsWindowVisible(h)) return TRUE; GetClassNameA(h,c,63); SendMessageA(h,WM_GETTEXT,255,(LPARAM)t); GetWindowRect(h,&r);
  printf("%s%d '%s' @%ld,%ld%s%s; ",!_stricmp(c,"Static")?"S":!_stricmp(c,"Button")?"B":!_stricmp(c,"Edit")?"E":!_stricmp(c,"ComboBox")?"C":!_stricmp(c,"ListBox")?"L":c,GetDlgCtrlID(h),t,(long)(r.left+r.right)/2,(long)(r.top+r.bottom)/2,(!_stricmp(c,"Button")&&SendMessageA(h,BM_GETCHECK,0,0))?" ON":"",IsWindowEnabled(h)?"":" off");
  if(!_stricmp(c,"ComboBox")||!_stricmp(c,"ListBox")){ int lb=!_stricmp(c,"ListBox"),i,n=SendMessageA(h,lb?LB_GETCOUNT:CB_GETCOUNT,0,0); printf("[");
    for(i=0;i<n&&i<60;i++){ char s[256]=""; SendMessageA(h,lb?LB_GETTEXT:CB_GETLBTEXT,i,(LPARAM)s); printf("%s|",s);} printf("] "); }
  return TRUE; }
static int dodlg(int argc,char**argv){ int i; char t[128]="";
  for(i=2;i<argc;i++){ char*e=strchr(argv[i],'='); Sleep(150); dlg=0; EnumWindows(finddlg,0); if(!dlg){puts("no dialog");return 1;}
    if(e){ int id=atoi(argv[i]); SetDlgItemTextA(dlg,id,e+1); }
    else { int id=atoi(argv[i]); HWND b=GetDlgItem(dlg,id); PostMessageA(b,BM_CLICK,0,0); } }
  if(argc==2){ dlg=0; EnumWindows(finddlg,0); if(!dlg){puts("no dialog");return 1;} GetWindowTextA(dlg,t,127); printf("DIALOG '%s': ",t); EnumChildWindows(dlg,dk,0); puts(""); }
  return 0; }
int main(int argc,char**argv){ wantmenu=argc>1&&!strcmp(argv[1],"menu"); HDESK d=OpenDesktopA("cad",0,FALSE,GENERIC_ALL); if(d) SetThreadDesktop(d); if(argc>1&&!strcmp(argv[1],"dlg")) return dodlg(argc,argv); if(argc>1 && (!strcmp(argv[1],"menu")||!strcmp(argv[1],"max")||!strcmp(argv[1],"cmd"))){ if(d) EnumDesktopWindows(d,findapp,0); else EnumWindows(findapp,0); if(!app){puts("no Anim8or window");return 1;} if(!strcmp(argv[1],"cmd")){ PostMessageA(app,WM_COMMAND,atoi(argv[2]),0); return 0; } if(!strcmp(argv[1],"max")){ ShowWindow(app,SW_MAXIMIZE); return 0; } { HMODULE m=LoadLibraryA("Z:\\home\\user\\tmp\\oc-try-anim8or\\t\\hook.dll"); if(!m) m=LoadLibraryA("C:\\hook.dll"); HOOKPROC p=(HOOKPROC)GetProcAddress(m,"proc@12"); if(!p) p=(HOOKPROC)GetProcAddress(m,"proc"); HHOOK hk=SetWindowsHookExA(WH_CALLWNDPROC,p,m,GetWindowThreadProcessId(app,0)); if(!hk){printf("hook failed %lu %p %p\n",GetLastError(),m,p);return 1;} SendMessageA(app,RegisterWindowMessageA("a8dump"),0,0); UnhookWindowsHookEx(hk); { FILE*f=fopen("C:\\menu.txt","r"); int c; if(f) while((c=fgetc(f))!=EOF) putchar(c); } return 0; } } if(d) EnumDesktopWindows(d,top,0); else { printf("no desktop %lu\n",GetLastError()); EnumWindows(top,0);} return 0; }
