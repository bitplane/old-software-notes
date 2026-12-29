/* hook.dll: loaded into Anim8or to write its menu to C:\menu.txt when asked (Wine keeps menus inside their process) */
#include <windows.h>
#include <stdio.h>
#include <string.h>
static void menu(FILE*f,HMENU m,int depth){ int i,n=GetMenuItemCount(m); for(i=0;i<n;i++){ char s[256]=""; HMENU sub=GetSubMenu(m,i); UINT st=GetMenuState(m,i,MF_BYPOSITION);
  GetMenuStringA(m,i,s,255,MF_BYPOSITION); if(!s[0]) strcpy(s,"---"); fprintf(f,"%*s%s",depth*2,"",s);
  if(sub){ fprintf(f," >\n"); menu(f,sub,depth+1);} else fprintf(f,"  (%u)%s%s\n",GetMenuItemID(m,i),(st&MF_CHECKED)?" [checked]":"",(st&(MF_GRAYED|MF_DISABLED))?" [grey]":""); } }
__declspec(dllexport) LRESULT CALLBACK proc(int c,WPARAM w,LPARAM l){ CWPSTRUCT*p=(CWPSTRUCT*)l;
  if(c==0 && p->message==RegisterWindowMessageA("a8dump")){ FILE*f=fopen("C:\\menu.txt","w"); if(f){ if(GetMenu(p->hwnd)) menu(f,GetMenu(p->hwnd),0); fclose(f);} }
  return CallNextHookEx(0,c,w,l); }
