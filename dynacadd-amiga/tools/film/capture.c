/* Read the Amiga screen without X11's optional shared-memory transport. */
#define _POSIX_C_SOURCE 200809L
#include <X11/Xlib.h>
#include <X11/Xutil.h>
#include <signal.h>
#include <stdio.h>
#include <time.h>

static volatile sig_atomic_t stop;

static void finish(int signal_number)
{
    (void)signal_number;
    stop = 1;
}

int main(void)
{
    enum { x = 127, y = 102, width = 1024, height = 820 };
    Display *display = XOpenDisplay(NULL);
    if (!display) {
        fputs("Cannot open the assigned X11 display\n", stderr);
        return 1;
    }
    signal(SIGTERM, finish);
    Window root = DefaultRootWindow(display);
    struct timespec next;
    clock_gettime(CLOCK_MONOTONIC, &next);
    while (!stop) {
        XImage *frame = XGetImage(display, root, x, y, width, height, AllPlanes, ZPixmap);
        if (!frame || frame->bits_per_pixel != 32 || frame->byte_order != LSBFirst ||
            frame->bytes_per_line != width * 4 || frame->red_mask != 0xff0000 ||
            frame->green_mask != 0x00ff00 || frame->blue_mask != 0x0000ff) {
            fputs("Unexpected screen pixel layout\n", stderr);
            return 1;
        }
        size_t written = fwrite(frame->data, width * 4, height, stdout);
        XDestroyImage(frame);
        if (written != height) {
            return 1;
        }
        next.tv_nsec += 33333333;
        if (next.tv_nsec >= 1000000000) {
            ++next.tv_sec;
            next.tv_nsec -= 1000000000;
        }
        clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, &next, NULL);
    }
    XCloseDisplay(display);
    return 0;
}
