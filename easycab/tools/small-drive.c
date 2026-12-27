#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdlib.h>
#include <sys/vfs.h>

/* Present a large disk to legacy Windows programs as a 512 MiB disk. */
int fstatfs(int fd, struct statfs *info)
{
    int (*real_fstatfs)(int, struct statfs *) = dlsym(RTLD_NEXT, "fstatfs");
    int result = real_fstatfs(fd, info);
    if (result == 0 && info->f_bsize > 0) {
        unsigned long capacity = (512UL * 1024 * 1024) / info->f_bsize;
        if (info->f_blocks > capacity) {
            info->f_blocks = capacity;
            if (info->f_bfree > capacity) info->f_bfree = capacity;
            if (info->f_bavail > capacity) info->f_bavail = capacity;
        }
    }
    return result;
}
