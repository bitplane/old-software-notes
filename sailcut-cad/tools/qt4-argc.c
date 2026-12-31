/* Sailcut 1.2.4 passes a short-lived argc to Qt 4, which retains the reference. */
extern void *dlsym(void *handle, const char *symbol);

void _ZN12QApplicationC2ERiPPci(void *application, int *argc, char **argv, int version)
{
    static int application_argc;
    typedef void (*constructor)(void *, int *, char **, int);
    constructor construct = (constructor)dlsym((void *)-1, "_ZN12QApplicationC2ERiPPci");

    application_argc = *argc;
    construct(application, &application_argc, argv, version);
    *argc = application_argc;
}
