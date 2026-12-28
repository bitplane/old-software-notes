/* clip [clear | dump PREFIX] - list clipboard formats; save CF_TEXT to PREFIX.txt, CF_DIB to PREFIX.bmp */
#include <windows.h>
#include <stdio.h>
int main(int argc, char **argv) {
    char path[300]; FILE *log, *f; UINT fmt = 0; HANDLE h;
    if (argc > 1 && !strcmp(argv[1], "clear")) { OpenClipboard(NULL); EmptyClipboard(); CloseClipboard(); return 0; }
    if (argc < 3) return 1;
    snprintf(path, sizeof path, "%s.log", argv[2]); log = fopen(path, "w");
    if (!OpenClipboard(NULL)) { fprintf(log, "cannot open\nEND\n"); return 1; }
    while ((fmt = EnumClipboardFormats(fmt))) {
        char name[100] = ""; GetClipboardFormatNameA(fmt, name, sizeof name);
        fprintf(log, "format %u %s\n", fmt, name);
    }
    if ((h = GetClipboardData(CF_TEXT))) {
        char *p = GlobalLock(h); snprintf(path, sizeof path, "%s.txt", argv[2]); f = fopen(path, "wb");
        fwrite(p, 1, strlen(p), f); fclose(f); GlobalUnlock(h);
    }
    if ((h = GetClipboardData(CF_DIB))) {
        BITMAPINFOHEADER *b = GlobalLock(h); SIZE_T n = GlobalSize(h);
        DWORD colors = b->biClrUsed ? b->biClrUsed : (b->biBitCount <= 8 ? 1u << b->biBitCount : 0);
        BITMAPFILEHEADER fh = {0x4d42, (DWORD)(14 + n), 0, 0, 14 + b->biSize + colors * 4 + (b->biCompression == 3 ? 12 : 0)};
        fprintf(log, "dib %ldx%ld %d bpp compression %lu\n", b->biWidth, b->biHeight, b->biBitCount, b->biCompression);
        snprintf(path, sizeof path, "%s.bmp", argv[2]); f = fopen(path, "wb");
        fwrite(&fh, 14, 1, f); fwrite(b, 1, n, f); fclose(f); GlobalUnlock(h);
    }
    CloseClipboard(); fprintf(log, "END\n"); fclose(log); return 0;
}
