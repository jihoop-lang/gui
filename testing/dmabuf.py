"""Import Vulkan's linear XR24 via EGL and check every visible row."""
import ctypes as c
import os
import socket
import struct
import subprocess
import sys

egl = c.CDLL("libEGL.so.1")
gl = c.CDLL("libGLESv2.so.2")
ptr, integer, uint = c.c_void_p, c.c_int, c.c_uint


def bind(lib, name, result, *args):
    fn = getattr(lib, name)
    fn.restype, fn.argtypes = result, args
    return fn


def attrs(*args):
    return (integer * (len(args) + 1))(*args, 0x3038)


def setup():
    # EGL_PLATFORM_SURFACELESS_MESA, with the normal display rendering device.
    d = bind(egl, "eglGetPlatformDisplay", ptr, uint, ptr, ptr)(0x31DD, None, None)
    assert d and bind(egl, "eglInitialize", uint, ptr, ptr, ptr)(d, None, None)
    config, count = ptr(), integer()
    choose = bind(egl, "eglChooseConfig", uint, ptr, ptr, ptr, integer, ptr)
    assert choose(d, attrs(0x3033, 1, 0x3040, 4), c.byref(config), 1, c.byref(count)) and count.value
    ctx = bind(egl, "eglCreateContext", ptr, ptr, ptr, ptr, ptr)(d, config, None, attrs(0x3098, 2))
    assert ctx and bind(egl, "eglMakeCurrent", uint, ptr, ptr, ptr, ptr)(d, None, None, ctx)
    print(bind(gl, "glGetString", c.c_char_p, uint)(0x1F01).decode())
    return d


def ext(name, result, *args):
    address = bind(egl, "eglGetProcAddress", ptr, c.c_char_p)(name)
    assert address, name
    return c.CFUNCTYPE(result, *args)(address)


def check(d, fd, width, height, stride):
    # EGL_LINUX_DMA_BUF_EXT, DRM_FORMAT_XRGB8888, DRM_FORMAT_MOD_LINEAR.
    a = attrs(0x3057, width, 0x3056, height, 0x3271, 0x34325258,
              0x3272, fd, 0x3273, 0, 0x3274, stride, 0x3443, 0, 0x3444, 0)
    image = ext(b"eglCreateImageKHR", ptr, ptr, ptr, uint, ptr, ptr)(d, None, 0x3270, None, a)
    if not image:
        print(f"{width} x {height}, stride {stride}, EGL error {hex(egl.eglGetError())}")
        return False
    tex, fbo = uint(), uint()
    gl.glGenTextures(1, c.byref(tex))
    gl.glBindTexture(0x0DE1, tex)
    ext(b"glEGLImageTargetTexture2DOES", None, uint, ptr)(0x0DE1, image)
    gl.glGenFramebuffers(1, c.byref(fbo))
    gl.glBindFramebuffer(0x8D40, fbo)
    gl.glFramebufferTexture2D(0x8D40, 0x8CE0, 0x0DE1, tex, 0)
    assert gl.glCheckFramebufferStatus(0x8D40) == 0x8CD5
    pixels = c.create_string_buffer(width * height * 4)
    gl.glReadPixels(0, 0, width, height, 0x1908, 0x1401, pixels)
    assert gl.glGetError() == 0
    gl.glDeleteFramebuffers(1, c.byref(fbo))
    gl.glDeleteTextures(1, c.byref(tex))
    assert ext(b"eglDestroyImageKHR", uint, ptr, ptr)(d, image)
    blue, red = b"\0\0\xff\xff", b"\xff\0\0\xff"
    outer = blue * width
    middle = blue * 13 + red * (width - 26) + blue * 13
    expected = outer * 5 + middle * (height - 10) + outer * 5
    data = pixels.raw
    row = width * 4
    bad = sum(data[i:i + row] != expected[i:i + row] for i in range(0, len(data), row))
    print(f"{width} x {height}, stride {stride}, {bad} incorrect rows", flush=True)
    return bad == 0


display = setup()
passed = True
parent, child = socket.socketpair()
with subprocess.Popen([sys.argv[1]], stdout=child) as process, parent, child:
    child.close()
    for _ in range(6):
        frame, fds, _, _ = socket.recv_fds(parent, 24, 1, socket.MSG_WAITALL)
        assert len(fds) == 1 and len(frame) == 24
        try:
            passed &= check(display, fds[0], *struct.unpack("=qqq", frame))
        finally:
            os.close(fds[0])
            parent.sendall(b"!")
    assert process.wait() == 0
assert passed
