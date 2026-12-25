/* glfix - an opengl32.dll that stands before Wine 11's own, for FloorPlan 3D v7. It mends two differences from Windows' OpenGL:
   1. Windows draws straight into a memory bitmap. The program counts on that: it mixes OpenGL and GDI in one bitmap and never
      calls glFlush. Wine draws into a buffer of its own. So this copies the bitmap in and out when the program changes over.
   2. The program picks things with polygons set to outlines. Windows still finds their insides, Mesa only their lines.
   Everything else is passed on. It changes nothing in the program. build.sh makes the lists of names from Wine's own file. */
#include <windows.h>
#include <stdio.h>
#include <string.h>
#include <GL/gl.h>
extern const char *names[]; extern void *real[]; extern const int nnames;
#include "idx.h"
#define R(ret, n, args) ((ret (WINAPI *)args)real[I_##n])
typedef void (WINAPI *WP)(GLint, GLint);
static HDC cur; static int inlist, mode = GL_RENDER, dirty, busy, w, h, top; static unsigned *bits; static FILE *lg;
#define L(...) do { if (lg) { fprintf(lg, __VA_ARGS__); fflush(lg); } } while (0)

static void look(void)   /* what bitmap is in the current memory DC? */
{
    DIBSECTION ds; bits = 0;
    if (cur && GetObjectType(cur) == OBJ_MEMDC && GetObjectA(GetCurrentObject(cur, OBJ_BITMAP), sizeof ds, &ds) == sizeof ds && ds.dsBm.bmBits && ds.dsBm.bmBitsPixel == 32)
        { bits = ds.dsBm.bmBits; w = ds.dsBm.bmWidth; h = ds.dsBm.bmHeight; top = ds.dsBmih.biHeight < 0; }
}
static void store(void)
{
    static const GLenum p[] = { GL_UNPACK_ROW_LENGTH, GL_UNPACK_SKIP_ROWS, GL_UNPACK_SKIP_PIXELS, GL_PACK_ROW_LENGTH, GL_PACK_SKIP_ROWS, GL_PACK_SKIP_PIXELS };
    for (int i = 0; i < 6; i++) R(void, glPixelStorei, (GLenum, GLint))(p[i], 0);
    R(void, glPixelStorei, (GLenum, GLint))(GL_UNPACK_ALIGNMENT, 4); R(void, glPixelStorei, (GLenum, GLint))(GL_PACK_ALIGNMENT, 4);
}
static void in(void)     /* bitmap to OpenGL */
{
    if (!busy) look();
    static WP wp; if (!wp) wp = (WP)R(PROC, wglGetProcAddress, (LPCSTR))("glWindowPos2i");
    if (!bits || !wp || busy || mode != GL_RENDER) return;
    /* some of these calls make Wine copy its old buffer over the bitmap, so work from a copy */
    unsigned *c = HeapAlloc(GetProcessHeap(), 0, w*h*4); busy = 1; GdiFlush(); memcpy(c, bits, w*h*4); R(void, glPushAttrib, (GLbitfield))(GL_ALL_ATTRIB_BITS); R(void, glPushClientAttrib, (GLbitfield))(GL_CLIENT_PIXEL_STORE_BIT);
    static const GLenum off[] = { GL_TEXTURE_1D, GL_TEXTURE_2D, GL_FOG, GL_BLEND, GL_ALPHA_TEST, GL_DEPTH_TEST, GL_STENCIL_TEST, GL_SCISSOR_TEST, GL_COLOR_LOGIC_OP, GL_LIGHTING };
    for (int i = 0; i < 10; i++) R(void, glDisable, (GLenum))(off[i]);
    R(void, glColorMask, (GLboolean, GLboolean, GLboolean, GLboolean))(1, 1, 1, 1); store();
    R(void, glPixelZoom, (GLfloat, GLfloat))(1, top ? -1 : 1); wp(0, top ? h : 0);
    R(void, glDrawPixels, (GLsizei, GLsizei, GLenum, GLenum, const void *))(w, h, 0x80E1, GL_UNSIGNED_BYTE, c); memcpy(bits, c, w*h*4); HeapFree(GetProcessHeap(), 0, c);
    R(void, glPopClientAttrib, (void))(); R(void, glPopAttrib, (void))(); busy = 0; dirty = 0; L("in  %p middle %x\n", cur, bits[w*(h/2+5)+w/2+7]);
}
static void out(void)    /* OpenGL to bitmap */
{
    static unsigned *row; GLint db; if (!busy) look(); if (!bits || !dirty || busy || mode != GL_RENDER) return;
    busy = 1; GdiFlush(); R(void, glPushAttrib, (GLbitfield))(GL_PIXEL_MODE_BIT); R(void, glPushClientAttrib, (GLbitfield))(GL_CLIENT_PIXEL_STORE_BIT); store();
    R(void, glGetIntegerv, (GLenum, GLint *))(GL_DRAW_BUFFER, &db); R(void, glReadBuffer, (GLenum))(db);
    if (!top) R(void, glReadPixels, (GLint, GLint, GLsizei, GLsizei, GLenum, GLenum, void *))(0, 0, w, h, 0x80E1, GL_UNSIGNED_BYTE, bits);
    else { row = HeapAlloc(GetProcessHeap(), 0, w*h*4); R(void, glReadPixels, (GLint, GLint, GLsizei, GLsizei, GLenum, GLenum, void *))(0, 0, w, h, 0x80E1, GL_UNSIGNED_BYTE, row);
        for (int y = 0; y < h; y++) memcpy(bits + w*y, row + w*(h-1-y), 4*w); HeapFree(GetProcessHeap(), 0, row); }
    R(void, glPopClientAttrib, (void))(); R(void, glPopAttrib, (void))(); busy = 0; dirty = 0; L("out %p middle %x\n", cur, bits[w*(h/2+5)+w/2+7]);
}
void drawing(void) { if (!inlist && !busy && mode == GL_RENDER) dirty = 1; }

static void peek(HDC c) { DIBSECTION q; HBITMAP b = GetCurrentObject(c, OBJ_BITMAP); if (lg && GetObjectA(b, sizeof q, &q) == sizeof q) L("  source bmp %p bits %p middle %x getpixel %lx\n", b, q.dsBm.bmBits, ((unsigned *)q.dsBm.bmBits)[1126*406+570], GetPixel(c, 570, 395)); }
/* GDI calls that read or write such a bitmap: gdi32's own first bytes are led here while the program runs */
#define HOOK(n, src, args, call) typedef BOOL (WINAPI *T_##n)args; static T_##n o_##n; static BOOL WINAPI h_##n args { \
    int s = cur && src == cur, d = cur && dc == cur; if (s || d) { look(); out(); } BOOL r = o_##n call; if (d) { L("%s onto %p from %p result %d; ", #n, cur, (void *)(size_t)(src), r); in(); } if (d && src) peek((HDC)(size_t)(src)); return r; }
HOOK(BitBlt, sc, (HDC dc, int x, int y, int cx, int cy, HDC sc, int sx, int sy, DWORD op), (dc, x, y, cx, cy, sc, sx, sy, op))
HOOK(StretchBlt, sc, (HDC dc, int x, int y, int cx, int cy, HDC sc, int sx, int sy, int sw, int sh, DWORD op), (dc, x, y, cx, cy, sc, sx, sy, sw, sh, op))
HOOK(PatBlt, 0, (HDC dc, int x, int y, int cx, int cy, DWORD op), (dc, x, y, cx, cy, op))
HOOK(ExtTextOutW, 0, (HDC dc, int x, int y, UINT f, const RECT *q, LPCWSTR t, UINT n, const INT *p), (dc, x, y, f, q, t, n, p))
static void *lead(const char *n, void *to)
{
    unsigned char *f = (void *)GetProcAddress(GetModuleHandleA("gdi32.dll"), n), *t; int k; DWORD old;
    if (f && !memcmp(f, "\x55\x89\xe5\x57\x56\x53", 6)) k = 6; else if (f && !memcmp(f, "\x8b\xff\x55\x8b\xec", 5)) k = 5; else { L("can't lead %s\n", n); return 0; }
    t = VirtualAlloc(0, 32, MEM_COMMIT|MEM_RESERVE, PAGE_EXECUTE_READWRITE); memcpy(t, f, k); t[k] = 0xe9; *(int *)(t+k+1) = (int)(f + k) - (int)(t + k + 5);
    VirtualProtect(f, 8, PAGE_EXECUTE_READWRITE, &old); f[0] = 0xe9; *(int *)(f+1) = (int)to - (int)(f + 5); VirtualProtect(f, 8, old, &old); return t;
}
static void leads(void)
{
    static int once; if (once) return; once = 1; void *t;
#define LEAD(n) if ((t = lead(#n, h_##n))) o_##n = (T_##n)t;
    LEAD(BitBlt) LEAD(StretchBlt) LEAD(PatBlt) LEAD(ExtTextOutW)
}

BOOL WINAPI my_wglMakeCurrent(HDC dc, HGLRC rc)
{
    if (cur) out();
    BOOL r = R(BOOL, wglMakeCurrent, (HDC, HGLRC))(dc, rc); cur = rc && r ? dc : 0; mode = GL_RENDER; dirty = 0; look(); L("-- %p %p bmp %p bits %p %dx%d top %d\n", dc, rc, dc ? GetCurrentObject(dc, OBJ_BITMAP) : 0, bits, w, h, top);
    if (bits) { leads(); in(); }
    return r;
}
BOOL WINAPI my_wglDeleteContext(HGLRC rc) { if (rc == R(HGLRC, wglGetCurrentContext, (void))()) { out(); cur = 0; bits = 0; } return R(BOOL, wglDeleteContext, (HGLRC))(rc); }
void WINAPI my_glFlush(void) { if (bits) { dirty = 1; out(); } else R(void, glFlush, (void))(); }
void WINAPI my_glFinish(void) { if (bits) { dirty = 1; out(); } else R(void, glFinish, (void))(); }
void WINAPI my_glNewList(GLuint l, GLenum m) { inlist = m == GL_COMPILE; R(void, glNewList, (GLuint, GLenum))(l, m); }
void WINAPI my_glEndList(void) { inlist = 0; R(void, glEndList, (void))(); }
static GLint pm[2];
void WINAPI my_glPolygonMode(GLenum f, GLenum m) { if (mode == GL_SELECT) { if (f != GL_BACK) pm[0] = m; if (f != GL_FRONT) pm[1] = m; } else R(void, glPolygonMode, (GLenum, GLenum))(f, m); }
GLint WINAPI my_glRenderMode(GLenum m)
{
    int was = mode; if (was == GL_RENDER && m != was) out();
    if (m == GL_SELECT && was != m) { R(void, glGetIntegerv, (GLenum, GLint *))(GL_POLYGON_MODE, pm); R(void, glPolygonMode, (GLenum, GLenum))(GL_FRONT_AND_BACK, GL_FILL); }
    mode = m; GLint r = R(GLint, glRenderMode, (GLenum))(m); L("mode %x -> %d\n", m, r);
    if (was == GL_SELECT && m != was && pm[0]) { R(void, glPolygonMode, (GLenum, GLenum))(GL_FRONT, pm[0]); R(void, glPolygonMode, (GLenum, GLenum))(GL_BACK, pm[1]); }
    return r;
}
void logcall(int i, unsigned *a)   /* only in builds made with DEBUG=1 */
{
    static int n; if (!lg || !bits || busy || n > 300000) return; n++;
    unsigned px = 0; static int nest; if (!strcmp(names[i], "glBegin")) nest = 1; if (!strcmp(names[i], "glEnd")) nest = 0;
    if (!nest && mode == GL_RENDER) { busy = 1; R(void, glReadPixels, (GLint, GLint, GLsizei, GLsizei, GLenum, GLenum, void *))(w/2+7, h/2+5, 1, 1, 0x80E1, GL_UNSIGNED_BYTE, &px); busy = 0; }
    fprintf(lg, "[%x] %s %x %x %x %x", px, names[i], a[0], a[1], a[2], a[3]);
    if (strstr(names[i], "dv")) { double *q = (double *)a[0]; fprintf(lg, " %g %g %g", q[0], q[1], q[2]); }
    if (!strcmp(names[i], "glOrtho") || !strcmp(names[i], "glRectd") || !strcmp(names[i], "glVertex2d")|| !strcmp(names[i], "glVertex3d")) for (int k = 0; k < 4; k++) fprintf(lg, " %g", ((double *)a)[k]);
    fprintf(lg, "\n");
}
BOOL WINAPI DllMain(HINSTANCE i, DWORD why, void *p)
{
    if (why != DLL_PROCESS_ATTACH) return TRUE;
    char d[300], f[300]; GetSystemDirectoryA(d, 280); lstrcatA(d, "\\opengl32.dll"); HMODULE m = LoadLibraryA(d);
    if (GetEnvironmentVariableA("GLFIX_LOG", f, 300)) lg = fopen(f, "w");
    if (!m || m == i) return FALSE;
    for (int k = 0; k < nnames; k++) real[k] = GetProcAddress(m, names[k]);
    return TRUE;
}
