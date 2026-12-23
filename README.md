# gui 0.1.0

[한국어](README.ko.md) · [Counter](examples/counter.jhp) · [Landscape](examples/hello.jhp)

A Linux window and 2D drawing library written in Jihoop. The examples
open a native Wayland or X11 window, draw with Vulkan, and lay out and
rasterize a bundled Korean TrueType font. The framework loads
`libvulkan.so.1` through `std.ffi`. No SDL, Pango, Cairo, FreeType,
libwayland or Xlib bindings are used by the framework.

![The dark theme rendered by the Jihoop Vulkan pipeline](examples/hello.png)

## Run

Use the workspace Jihoop compiler and libraries with `std.socket_stream`,
`socket.receive_fds` and `os_write_pipe`. The runtime requires x86-64 or AArch64 Linux with
glibc 2.34 or later and a Vulkan 1.1 driver. A software Vulkan
device such as Mesa lavapipe also works. No C compiler, shader compiler,
Vulkan SDK, or system font package is needed to run the examples.
Layout-aware keyboard input and its tests also use `libxkbcommon.so.0`.

Use `jpm install gui` to install the landscape example with its fonts.
Run it with `gui`. For builds and tests in this checkout, use
[jbuild](https://github.com/jihoop-lang/jbuild).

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
  With the installed command, run `mkdir -p out` before `gui --snapshot`.
  The example finds its fonts next to the checkout's `out/` directory or
  in `./assets`. Set `JIHOOP_GUI_ASSETS` to move the assets.

## Use in another project

Run `jpm deps add gui` in the project or use Jihoop directly.

```sh
jihoop add gui git https://github.com/jihoop-lang/gui.git branch main
```

Commit `jihoop.jihoop` and `jihoop.lock` together. Import the
[module](mod.jhp) with `import gui as ui`. If your application uses
`ui.bundled_font`, add `tree "@gui/assets" "assets"` to its
`release.jbuild`. jbuild then includes the fonts from the locked gui commit
in GitHub releases and jpm source installations. For a local build, run
`export JIHOOP_GUI_ASSETS="$(jihoop path gui)/assets"` in the project.

Keep a zeroed `ui.Window` at a stable address on one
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

## Keyboard, clipboard and fixed cells

- Call `ui.enable_keyboard(&w)` after opening a window to receive
  `Stroke(code, mods)` for presses and repeats. This replaces the
  default `Key` and `Scan` events. Wayland supplies the XKB keymap and
  repeat rate. X11 supplies the server's keysyms. Printable codes are
  Unicode scalars. Backspace, Tab, Return and Escape use 8, 9, 13 and 27.
  Navigation keys, `HANGUL` and `F1` through `F12` use codes above Unicode.
  Test the `SHIFT`, `CTRL`, `ALT` and `SUPER` bits of `mods`.
- For desktop text input, call `ui.enable_text_input(&w, entries, ui.PlainText)`
  after enabling the keyboard. Pass the same environment as `ui.open`.
  Terminals use `ui.TerminalText`. Call the same function again to change
  the purpose when focus moves between text and a terminal in one window.
  Report the insertion point with
  `ui.text_cursor(&w, ui.rect(x, y, width, height))` in logical pixels.
  Wayland uses `text-input-v3`. X11 checks `XMODIFIERS`, then GTK and Qt
  input module settings and the X server's input method owners. It loads
  `libFcitx5GClient.so.2` for Fcitx 5 or `libibus-1.0.so.5` for IBus.
  Language shortcuts belong to the desktop. Keep handling `Stroke` for
  unconsumed keys, including when enabling text input returns false.
- Insert UTF-8 from `Commit(data, bytes)` exactly once. Draw
  `Preedit(data, bytes, begin, end)` temporarily at the insertion point.
  The cursor or selection uses byte offsets. A pair of −1 values hides
  the cursor. A zero-length preedit clears the composition. Copy the
  text before polling again if you need it for a later frame. The library
  does not send the contents of the application to the input method.
- The left button emits `Click` and `Release`. Middle and right emit
  `MouseButton(button, down, x, y)` with numbers 2 and 3. Use
  `ui.modifiers(&w)` for the current modifier bits.
- `ui.copy_text(&w, data, bytes)` copies UTF-8 into window-owned storage.
  Wayland needs a serial from an input event. `ui.request_paste(&w)`
  starts one request. Consume `Clipboard(data, bytes)` before requesting
  another paste. Empty or unavailable data can have zero bytes.
  Check both boolean results. The limit is `ui.CLIPBOARD_LIMIT`
  (262,016 bytes), subject to the X server's request limit.
- `ui.poll_with_fds(&w, milliseconds, &watches[0], n)` waits for a window
  event or up to 32 caller-owned `libjihoop.linux.PollFd` entries made
  with `poll_fd`. `Wake(index, mask)` reports the first ready index and
  Linux poll flags. The caller handles reads, writes, hangup and closure.
- `ui.bundled_font(&w, entries, bold)` finds Nanum Gothic in the asset
  directory. For a changing text grid, set `face`, up to two `fallback`
  faces and `pixels` on a `ui.CellFont`. Call
  `ui.cell_text(&w, style, rect, data, bytes, rgb)` once per UTF-8 cluster
  during a frame. It clips to the cell without retaining the input.
  See [the cell rendering test](tests/cells.jhp).

## How a frame reaches the screen

- [Vulkan](vulkan/mod.jhp) selects a graphics device, allocates images,
  buffers and descriptors, and records and fences each frame.
  [Jihoop shader code](vulkan/shaders.jhp) emits SPIR-V words for an
  instanced triangle strip and an antialiased rounded-rectangle distance
  function. A sampled R8 atlas supplies glyph coverage.
- [TrueType](font/mod.jhp) reads `glyf` outlines, simple and composite
  glyphs, cmap 4/12, advances and basic kern pairs. It flattens quadratic
  curves and accumulates nonzero winding coverage on eight subscanlines.
  The 2048×2048 atlas caches face, size and glyph combinations. When full,
  it resets at the next frame and labels refresh on use. A missing cell
  glyph may show a placeholder. A label that cannot fit can still fail
  preparation. Modern Hangul jamo are composed. Complex script shaping,
  bidi, hinting, CFF and text editing are outside this version.
- [Wayland](wayland/mod.jhp) speaks the socket protocol, including
  xdg-shell, optional decorations, fractional scale and buffer releases.
  A Vulkan transfer copies the color image into a linear XR24 DMA-BUF
  on compatible systems. Vulkan and the compositor use the same row
  stride rounded up to 256 bytes, preserving the visible width even in
  narrow windows. Two slots alternate after compositor release.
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
| `jbuild test input/strokes input/wake wayland/keyboard wayland/clipboard` | Keymaps, repeats, descriptor readiness and clipboard pipes over local sockets. |
| `jbuild test unit/text wayland/text input/purpose` | UTF-8 lifetimes, composition, focus, input purpose and cursor updates. |
| `jbuild test wayland/stride` | Visible width and padded row stride in a DMA-BUF request. |
| `jbuild test headless/shm` | Run the window on a private jway output. Compare actual frames with both snapshots and replay pointer, keyboard, move and resize operations. Requires Vulkan, Jihoop Script and the sibling jway repository. |
| `jbuild test headless/dma` | Repeat the interaction through the optional EGL build of jway and require DMA-BUF presentation after every resize. |
| `jbuild test dmabuf/stride` | Compare every exported pixel across resizes using the EGL importer in the sibling jway checkout. Requires the workspace Jihoop Script, EGL, GLES 2 and a GPU with linear DMA-BUF support. |
| `jbuild test selection/utf8` | Two X11 clients and the clipboard size limit on a private Xwayland server running on jway. |
| `jbuild test smoke` | Offscreen Vulkan pixels, batching, 150% scale and readback. |
| `jbuild test snapshots` | Reproduce both themes at both optimization levels. |
| `jbuild test display/wayland` | Connect to Wayland. Use `display/shm` for shared memory or `display/x11` for X11. |
| `jbuild test shaders` | Both generated modules with SPIRV-Tools' `spirv-val`. |
| `jbuild test abi` | Vulkan sizes, alignments and field offsets against the installed C headers. Requires `cc` and Vulkan headers for this test only. |
| `jbuild test x11` | Run the same input and pixel checks on Xwayland with MIT-SHM enabled and disabled. The Script fixture checks the child socket's PID and uses a temporary Xauthority file. |

Set `VK_INSTANCE_LAYERS=VK_LAYER_KHRONOS_validation` with the layer
installed to check API usage during `jbuild test smoke`. Set `VK_DRIVER_FILES`
to a driver's ICD JSON file to test a specific implementation.
