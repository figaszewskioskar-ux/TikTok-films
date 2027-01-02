"""Which graphics card will Blender draw with?  Prints the OpenGL renderer of a screenless EGL context; exit code 1 when it is not NVIDIA."""
import ctypes as C, os, sys
E = C.CDLL('libEGL.so.1'); P = C.c_void_p; E.eglGetDisplay.restype = P; E.eglGetProcAddress.restype = P; E.eglCreateContext.restype = P; A = lambda *a: (C.c_int * len(a))(*a)
f = E.eglGetProcAddress(b'eglGetPlatformDisplayEXT'); D = None
q = E.eglGetProcAddress(b'eglQueryDevicesEXT')
if q and f and not os.environ.get('KARTA'):
    dev = (P * 16)(); n = C.c_int(); C.CFUNCTYPE(C.c_uint, C.c_int, C.POINTER(P), C.POINTER(C.c_int))(q)(16, dev, C.byref(n))
    if n.value: D = C.CFUNCTYPE(P, C.c_uint, P, P)(f)(0x313F, dev[0], None)      # EGL_PLATFORM_DEVICE_EXT
D = P(D or E.eglGetDisplay(None)); a, b = C.c_int(), C.c_int()
if not E.eglInitialize(D, C.byref(a), C.byref(b)): sys.exit('EGL nie dziala (brak sterownika?)')
E.eglBindAPI(0x30A2); cf = (P * 1)(); n = C.c_int(); E.eglChooseConfig(D, A(0x3040, 0x0008, 0x3033, 0x0001, 0x3038), cf, 1, C.byref(n)); x = E.eglCreateContext(D, cf[0] if n.value else None, None, A(0x3098, 4, 0x30FB, 3, 0x30FD, 1, 0x3038))
if not x: sys.exit('Nie udalo sie utworzyc kontekstu OpenGL 4.3')
E.eglMakeCurrent(D, None, None, P(x)); g = C.CFUNCTYPE(C.c_char_p, C.c_uint)(E.eglGetProcAddress(b'glGetString')); r = ' / '.join((g(k) or b'?').decode() for k in (0x1F00, 0x1F01, 0x1F02)); print('Karta OpenGL:', r)
try:      # which card is it really?  (number for CUDA / nvidia-smi)
    u, v = C.c_ssize_t(), C.c_ssize_t(); X = lambda n: E.eglGetProcAddress(n); C.CFUNCTYPE(C.c_uint, P, C.c_int, C.POINTER(C.c_ssize_t))(X(b'eglQueryDisplayAttribEXT'))(D, 0x322C, C.byref(u)); ok = C.CFUNCTYPE(C.c_uint, P, C.c_int, C.POINTER(C.c_ssize_t))(X(b'eglQueryDeviceAttribEXT'))(P(u.value), 0x323A, C.byref(v)); print('Numer karty:', v.value if ok else '?', '(chciany:', os.environ.get('KARTA', '-') + ')')
    if ok and os.environ.get('KARTA') and v.value != int(os.environ['KARTA']): sys.exit('To nie ta karta, o ktora prosilem.')
except (TypeError, ValueError): pass
sys.exit(0 if 'nvidia' in r.lower() and 'llvmpipe' not in r.lower() else 'To nie jest karta NVIDIA - przerywam, zeby nie liczyc na procesorze.')
