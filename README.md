# gui 0.2.0

[한국어](README.ko.md) · [Counter](examples/counter.jhp) · [Landscape](examples/hello.jhp)

A Linux window and 2D drawing library written in Jihoop 0.11.0. The examples
open a native Wayland or X11 window, draw with Vulkan, and lay out and
rasterize a bundled Korean TrueType font. The framework loads
`libvulkan.so.1` through `std.ffi`. No SDL, Pango, Cairo, FreeType,
libwayland or Xlib bindings are used by the framework.

![The dark theme rendered by the Jihoop Vulkan pipeline](examples/hello.png)

## Run

Use the matching Jihoop compiler and standard library on x86-64 or AArch64
Linux with glibc 2.34 or later and a Vulkan 1.1 driver. A software Vulkan
device such as Mesa lavapipe also works. No C compiler, shader compiler,
Vulkan SDK, or system font package is needed to run the examples.

Use [jbuild](https://github.com/jihoop-lang/jbuild) for builds and tests.

```sh
jbuild build
out/hello
```

Click either button, or use Tab, Shift+Tab or the arrows to move focus.
Space and Enter activate the focused control. Esc closes the window. The
[light theme](examples/light.png) and three landscape palettes are drawn
from the same Jihoop primitives. The [counter](examples/counter.jhp)
is a smaller starting point. Run it from the checkout with
`jbuild run examples/counter.jhp`.

- jbuild uses `../jihoop/out/jihoop` or the command on PATH. Set
  `JIHOOP` to an absolute path to choose a compiler.
- Automatic selection tries Wayland first. Set `JIHOOP_GUI_BACKEND=wayland`
  or `JIHOOP_GUI_BACKEND=x11` to select one. `JIHOOP_GUI_SHM=1` forces
  the Wayland shared-memory path.
- `out/hello --snapshot` uses the same Vulkan pipeline without a display
  and writes `out/dark.bmp` and `out/light.bmp` in the current directory.
  The example finds its fonts next to the checkout's `out/` directory or
  in `./assets`. Set `JIHOOP_GUI_ASSETS` to move the assets.

## Use from a sibling package

Run `jihoop add gui path ../gui` in the consumer and write
`import gui as ui`. The example uses the same [entry point](mod.jhp)
by relative path. Keep a zeroed `ui.Window` at a stable address on one
thread. Call `ui.open(&w, title, width, height, argv + argc + 1)` for a
window or `ui.offscreen(&w, width, height)` for a display-free target.

1. Load a TrueType face with `ui.load_font(&w, path)`. Prepare a zeroed
   `ui.Label` with `ui.prepare(&w, &label, face, 18, "안녕하세요")`.
   Replacement leaves the old label usable on failure. Call `ui.measure`
   before reading a label's width, height or baseline after a scale change.
2. Start a frame with `ui.clear(&w, 0x11131f)`. Use `ui.rect`, `fill`,
   `rounded`, `stroke`, `line`, `text`, and `button` in paint order.
   `paint` accepts a `Paint` with two RGBA stops, a stroke and edge
   softness. Use `ui.gradient` or `ui.solid` for defaults. A zero stroke fills
   the shape. Coordinates are logical pixels from the upper left.
3. Use `clip` or `round_clip` and balance each call with `unclip` before
   `present`. The stack supports 31 nested regions including one rounded
   ancestor. Adjacent primitives with a common clip become one instanced
   draw. `ui.capture` writes a top-down BGRA bitmap. `ui.read_pixels` returns
   borrowed device-pixel data valid until the next draw, resize or close.
4. Call `ui.wait` between frames or `ui.poll(&w, milliseconds)` for a timeout.
   `Redraw` exposes updated dimensions. `ui.input(&state, &bounds[0], n, event)`
   updates a zeroed `ui.Controls` in rectangle order and returns the activated
   index or −1. It handles focus traversal, key activation, hover, and a
   press and release on the same control. `activated` is a simpler press-only
   helper. `Key` represents controls, `Scan` reports remaining evdev key
   transitions, and `Scroll` uses 1/256 pixel units.
5. Check boolean results and handle `Quit` and `Failed`. Release labels
   with `ui.release`, then `ui.close(&w)`. The window owns its faces, atlas,
   GPU allocations, and display connection. Do not copy live owners.

## How a frame reaches the screen

- [Vulkan](vulkan/mod.jhp) selects a graphics device, allocates images,
  buffers and descriptors, and records and fences each frame.
  [Jihoop shader code](vulkan/shaders.jhp) emits SPIR-V words for an
  instanced triangle strip and an antialiased rounded-rectangle distance
  function. A sampled R8 atlas supplies glyph coverage.
- [TrueType](font/mod.jhp) reads `glyf` outlines, simple and composite
  glyphs, cmap 4/12, advances and basic kern pairs. It flattens quadratic
  curves and accumulates nonzero winding coverage on eight subscanlines.
  The 2048×2048 atlas caches face, size and glyph combinations for the
  lifetime of the window. A full atlas makes preparation fail. Modern
  Hangul jamo are composed. Complex script shaping, bidi, hinting, CFF,
  IME composition and text editing are outside this version.
- [Wayland](wayland/mod.jhp) speaks the socket protocol, including
  xdg-shell, optional decorations, fractional scale and buffer releases.
  A Vulkan transfer copies the color image into a linear XR24 DMA-BUF
  on compatible systems. Two slots alternate after compositor release.
  Import or allocation failure falls back to mapped readback and `wl_shm`.
- [X11](x11/mod.jhp) supports local Unix displays with 24-bit TrueColor
  in 32-bit little-endian pixels. It reads the display cookie from
  Xauthority, uses MIT-SHM 1.2 when offered, and otherwise uploads rows
  to a pixmap with PutImage. Both display paths own presentation directly.
  There is no Vulkan WSI swapchain. GPU completion is currently synchronous
  and the maximum target is 8192×8192 device pixels, subject to device limits.

The unmodified Nanum Gothic Regular and Bold files are from
[Google Fonts](https://github.com/google/fonts/tree/main/ofl/nanumgothic),
copyright NHN Corporation, under the [SIL Open Font License](assets/OFL.txt).

## Verify

Use `jbuild test --list` to see every case and its location in the [test plan](build.jbuild).
Read the setup and expectations with `jbuild test --show unit/focus`.
Run `jbuild test unit/focus` for just that case or `jbuild test unit` for the group.

| Command | What it checks |
| --- | --- |
| `jbuild test` | Input packets, focus, parsing both fonts, shader reproducibility, package import and native cross-builds. No display or GPU needed. |
| `jbuild test smoke` | Offscreen Vulkan pixels, batching, 150% scale and readback. |
| `jbuild test snapshots` | Reproduce both themes at both optimization levels. |
| `jbuild test display/wayland` | Connect to Wayland. Use `display/shm` for shared memory or `display/x11` for X11. |
| `jbuild test shaders` | Both generated modules with SPIRV-Tools' `spirv-val`. |
| `jbuild test abi` | Vulkan sizes, alignments and field offsets against the installed C headers. Requires `cc` and Vulkan headers for this test only. |
| `jbuild test x11` | Input, resize and image comparisons in private Xvfb servers with and without MIT-SHM. Uses Xvfb, xdotool, xwd and ImageMagick. |

Set `VK_INSTANCE_LAYERS=VK_LAYER_KHRONOS_validation` with the layer
installed to check API usage during `jbuild test smoke`. Set `VK_DRIVER_FILES`
to a driver's ICD JSON file to test a specific implementation.
