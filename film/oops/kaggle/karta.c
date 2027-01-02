/* Blender asks EGL for "the default screen", which is always the first card.  This libEGL.so.1 stands in front of the real one and answers with card number KARTA.
   gcc -shared -fPIC -Wl,-soname,libEGL.so.1 -o dir/libEGL.so.1 karta.c -Wl,--no-as-needed dir/libEGR.so.1      (libEGR.so.1 = copy of the real library with that one letter changed in its name; everything else goes straight to it) */
#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
typedef void *P; typedef void (*F)(void);
static P real(void) { static P h; if (!h) h = dlopen("libEGR.so.1", RTLD_NOW); if (!h) { fprintf(stderr, "karta: %s\n", dlerror()); _exit(9); } return h; }
static F get(const char *n) { F (*g)(const char *) = (F (*)(const char *)) dlsym(real(), "eglGetProcAddress"); return g(n); }
P eglGetDisplay(P native) {
  static P D; if (D) return D;
  P dev[16]; int n = 0, k = atoi(getenv("KARTA") ? getenv("KARTA") : "0");
  unsigned (*q)(int, P *, int *) = (void *) get("eglQueryDevicesEXT"); P (*pd)(unsigned, P, const int *) = (void *) get("eglGetPlatformDisplayEXT");
  if (!q || !pd || !q(16, dev, &n) || k >= n) { fprintf(stderr, "karta: nie ma karty nr %d (jest %d)\n", k, n); _exit(9); }
  return D = pd(0x313F, dev[k], NULL);
}
F eglGetProcAddress(const char *n) { return strcmp(n, "eglGetDisplay") ? get(n) : (F) eglGetDisplay; }
