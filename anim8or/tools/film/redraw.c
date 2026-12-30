/* keeps the Anim8or window freshly painted: invalidates it twice a second while no mouse button is down */
#include <windows.h>
#include <string.h>
static HWND app; static BOOL CALLBACK f(HWND h,LPARAM l){char c[64];GetClassNameA(h,c,63);if(!strcmp(c,"Anim8or")){app=h;return FALSE;}return TRUE;}
int main(void){HDESK d=OpenDesktopA("cad",0,FALSE,GENERIC_ALL);if(d)SetThreadDesktop(d);
 for(;;){app=0;if(d)EnumDesktopWindows(d,f,0);else EnumWindows(f,0);if(!app)return 0;
  if(!(GetAsyncKeyState(VK_LBUTTON)&0x8000))RedrawWindow(app,0,0,RDW_INVALIDATE|RDW_ALLCHILDREN|RDW_FRAME);Sleep(500);}}
