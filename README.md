# gui 0.5.1

[Manual](https://jihoop-lang.github.io/gui/) · [한국어](README.ko.md) · [Counter](examples/counter.jhp) · [Landscape](examples/hello.jhp) · [Image viewer](examples/image.jhp)

A Linux window and 2D drawing library written in Jihoop. The examples
open a native Wayland window, draw with Vulkan, and lay out and
rasterize a bundled Korean TrueType font. The framework loads
`libvulkan.so.1` through `std.ffi`. Only the optional color emoji path
uses Pango and Cairo.

**Compatibility in 0.5.1** · GUI and canvas now build with Jihoop compilers
that infer `str` for string literals and infer function results. Existing
applications can keep their calls unchanged.

**Canvas** · Build a compositor with the standalone [canvas](canvas/mod.jhp)
package. Share Vulkan images through DMA-BUF, select a GPU by DRM node
and forward physical keys. See the [image guide](docs/images.md).

**Image playback** · Use [`ui.fit_image` and `ui.Playback`](#display-an-image)
to fit pictures to a window and schedule GIF frames from a file or a memory buffer.
Version 0.5.1 uses [image 0.2.2](https://github.com/jihoop-lang/image/releases/tag/v0.2.2)
and [compress 0.1.2](https://github.com/jihoop-lang/compress/releases/tag/v0.1.2).

**Upgrading from 0.1.0** · Windows now require Wayland. Offscreen rendering
still works without a display. Remove the `entries` argument from
`ui.enable_text_input`. The clipboard now accepts up to 256 KiB of UTF-8 text.

![The dark theme rendered by the Jihoop Vulkan pipeline](examples/hello.png)

## Run

Use Git and a [Jihoop build from main](https://github.com/jihoop-lang/jihoop/tree/main).
The catalog and project tasks were added after the `v0.19.0` tag.
The runtime requires x86-64 or AArch64 Linux with
glibc 2.34 or later and a Vulkan 1.1 driver. A software Vulkan
device such as Mesa lavapipe also works. No C compiler, shader compiler,
Vulkan SDK, or system font package is needed to run the examples.
Layout-aware keyboard input and its tests also use `libxkbcommon.so.0`.

To install the landscape example with its fonts and run it on Wayland, use

```sh
jihoop install gui
jihoop tool run gui
```

The catalog selects `jihoop install https://github.com/jihoop-lang/gui.git --branch main`.
To install your own checkout, run `jihoop install .` in it.

For a local build, fetch the locked dependencies once before building
offline. With sibling checkouts, you can use
`jihoop fetch --local compress ../compress --local image ../image` instead.

```sh
jihoop fetch
jihoop build --offline
out/hello
```

Click either button, or use Tab, Shift+Tab or the arrows to move focus.
Space and Enter activate the focused control. Esc closes the window. The
[light theme](examples/light.png) and three landscape palettes are drawn
from the same Jihoop primitives. The [counter](examples/counter.jhp)
is a smaller starting point. Run it from the checkout with
`jihoop run examples/counter.jhp`.

- Run `jihoop build --list` for the landscape, counter and image viewer
  targets. Use `jihoop ci --offline` to check the default suite at both
  optimization levels.
- Opening a window requires a Wayland compositor. `WAYLAND_DISPLAY` defaults to
  `wayland-0`. Relative socket paths resolve under `XDG_RUNTIME_DIR`.
  Set `JIHOOP_GUI_SHM=1` to force shared-memory presentation.
- `out/hello --snapshot` uses the same Vulkan pipeline without a display
  and writes `out/dark.bmp` and `out/light.bmp` in the current directory.
  With the installed command, run `mkdir -p out` before `gui --snapshot`.
  The example finds its fonts next to the checkout's `out/` directory or
  in `./assets`. Set `JIHOOP_GUI_ASSETS` to move the assets.

## Choose the lightweight canvas

For a compositor or another program that needs only windows, shapes and
textures, use the [canvas directory](canvas/mod.jhp) from this checkout.
Run `jihoop add canvas path ../gui/canvas` and write
`import canvas as ui`. You can copy the directory on its own. It has no
other Jihoop dependencies or assets. It uses one white texel for solid
geometry and allocates no glyph cache.

Canvas can also [sample DMA-BUF images and render to scanout buffers](docs/images.md).
These optional paths share linear images with Wayland clients or a DRM/KMS
display. A compositor can use them without loading the rest of gui.
On a multi-GPU system, call `ui.prefer_drm(&w, fd)` before opening the
window to favor the GPU attached to a DRM card or render node.

The full gui adds text, emoji, controls, file decoding and GIF playback.
To keep the import unchanged, point the same dependency at `../gui` and
run `jihoop fetch`. Existing `import gui as ui` code still works. The standalone
`canvas` package is available from `v0.5.0`.

## Use in another project

Run `jihoop add gui` in your project to lock a commit from `main`.
To use the published `v0.5.1` tag instead, run

```sh
jihoop add gui git https://github.com/jihoop-lang/gui.git tag v0.5.1
```

Commit `project.jhp` and `jihoop.lock` together. Import the
[module](mod.jhp) with `import gui as ui`. If your application uses
`ui.bundled_font`, add `pub fn resources() = [tree("@gui/assets", "assets")]`
to `project.jhp`. Both `jihoop stage` and `jihoop install` copy fonts
from the locked gui commit. For a local build, run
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
   ancestor. Adjacent primitives with the same clip, texture and source limits
   share one instanced draw. `ui.capture` writes a top-down BGRA bitmap.
   `ui.read_pixels` returns borrowed device-pixel data valid until the next
   draw, resize or close.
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

## Display an image

Run `jihoop run examples/image.jhp` in this checkout to open the bundled
PNG. Pass a file with `jihoop run examples/image.jhp -- photo.jpg`.
Space switches between fitting the whole image and cropping the center
to fill the window. Esc closes it.

The standalone [image package](https://github.com/jihoop-lang/image) decodes
PNG, JPEG, BMP, QOI, GIF and lossless WebP in Jihoop. No system image
codecs are needed. The viewer plays animated GIFs with a minimum delay of
10 ms per frame. Try `jihoop run examples/image.jhp -- tests/data/first.gif`.
`ui.load_image` returns just the first frame.
Load once after opening the window and reuse the handle across redraws.

```jihoop
let img = ui.load_image(&w, "photo.png")
if img.width == 0 { return 1 }
let ok = ui.clear(&w, 0x11131f) &&
         ui.image(&w, img, ui.rect(20, 20, 400, 300)) && ui.present(&w)
ui.free_image(&w, img)
if !ok { return 2 }
```

- `ui.image_rgba(&w, width, height, data, bytes)` copies tightly packed,
  top-down RGBA8 with straight alpha. Supply at least `width * height * 4`
  bytes. This path needs no codec.
- Both loaders return a `ui.Image` with the original pixel dimensions,
  or zero dimensions on failure. Files are limited to 64 MiB. Each axis
  allows 1–8192 pixels within device limits.
- `ui.image` stretches the image to the destination in logical pixels.
  `ui.image_region(&w, img, src, dst)` scales a nonempty rectangle inside
  the source in **image pixels**. Linear filtering stays inside that crop.
  Both calls respect paint order, `clip` and `round_clip`.
- Handles belong to one window. `ui.free_image` invalidates all copies.
  Queued draws survive until the next `clear`. Closing the window releases
  all remaining images, including those still in the last frame.

`ui.fit_image(width, height, box)` centers an image
inside a rectangle and preserves its proportions. For playback, see the
[viewer](examples/image.jhp). Assign the result of `image.open(path)` or
`image.open_bytes(data, bytes, max_pixels)` to `sequence` on a zeroed
`ui.Playback`. The player owns this sequence. Call
`ui.play_frame(&w, &player, now)` before drawing `player.current`.
Use monotonic milliseconds. `ui.frame_wait(&player, now)` returns the
delay until the next frame, zero when due, or −1 for a still image.
You can skip hidden players. On a later frame error, playback stops
and the previous image remains available. Call
`ui.free_playback(&w, &player)` before closing the window.

## Update a BGRA frame

In either canvas or gui, start with `var img = zeroed(ui.Image)`.
Pass tightly packed top-down BGRA8 bytes with premultiplied color channels
to `ui.upload_bgra(&w, &img, width, height, data, bytes)`. You can reuse
the input immediately after the call.

An upload with matching dimensions updates the texture in place. Resizing
replaces it. Stale handles, handles from a different window and images
still used by a frame are rejected. Update after `ui.clear` and before
drawing. `ui.blit(&w, img, dst)` samples from the top left at integer
reductions. Halving the width samples columns 0, 2, 4 and so on.
Release the texture with `ui.free_image(&w, img)`.

## Keyboard, clipboard and fixed cells

- For physical key forwarding, call `ui.enable_raw_keyboard(&w)` just after
  opening the window. Every press and release, including controls, arrives
  as `Scan(code, down)`. This mode and `ui.enable_keyboard` are mutually exclusive.
- Call `ui.enable_keyboard(&w)` after opening a window to receive
  `Stroke(code, mods)` for presses and repeats. This replaces the
  default `Key` and `Scan` events. Wayland supplies the XKB keymap and
  repeat rate. Printable codes are Unicode scalars. Backspace, Tab, Return
  and Escape use 8, 9, 13 and 27.
  Navigation keys, `HANGUL` and `F1` through `F12` use codes above Unicode.
  Test the `SHIFT`, `CTRL`, `ALT` and `SUPER` bits of `mods`.
- After enabling the keyboard, call `ui.enable_text_input(&w, ui.PlainText)`
  to use the compositor's `text-input-v3` input method. Terminals use
  `ui.TerminalText`. Call the same function again to change the purpose
  when focus moves between text and a terminal in one window.
  Report the insertion point with
  `ui.text_cursor(&w, ui.rect(x, y, width, height))` in logical pixels.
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
  Check both boolean results. The limit is `ui.CLIPBOARD_LIMIT` (256 KiB).
- `ui.poll_with_fds(&w, milliseconds, &watches[0], n)` waits for a window
  event or up to 32 caller-owned `libjihoop.linux.PollFd` entries made
  with `poll_fd`. `Wake(index, mask)` reports the first ready index and
  Linux poll flags. The caller handles reads, writes, hangup and closure.
- `ui.bundled_font(&w, entries, bold)` finds Nanum Gothic in the asset
  directory. For a changing text grid, set `face`, up to two `fallback`
  faces and `pixels` on a `ui.CellFont`. Call
  `ui.cell_text(&w, style, rect, data, bytes, rgb)` once per UTF-8 cluster
  during a frame. It clips to the cell without retaining the input.
  Set `style.fallback[1] = ui.emoji_fallback(&w)` to enable color emoji
  for cells in this window and load a monochrome fallback when available.
  Color requires a compatible system font such as Noto Color Emoji and
  `libpangocairo-1.0.so.0`. Run `jihoop test emoji/clusters` to check both.
  See [the cell rendering test](tests/cells.jhp).

## How a frame reaches the screen

- [Vulkan](canvas/vulkan/mod.jhp) selects a graphics device, allocates images,
  buffers and descriptors, and records and fences each frame.
  [Jihoop shader code](canvas/vulkan/shaders.jhp) emits SPIR-V words for an
  instanced triangle strip and an antialiased rounded-rectangle distance
  function. A premultiplied BGRA atlas holds white masks and color emoji.
- [TrueType](font/mod.jhp) reads `glyf` outlines, simple and composite
  glyphs, cmap 4/12, advances and basic kern pairs. It flattens quadratic
  curves and accumulates nonzero winding coverage on eight subscanlines.
  The 2048×2048 atlas caches face, size and glyph combinations. When full,
  it resets at the next frame and labels refresh on use. A missing cell
  glyph may show a placeholder. A label that cannot fit can still fail
  preparation. Modern Hangul jamo are composed. Complex script shaping,
  bidi, hinting, CFF and text editing are outside this version.
- [Wayland](canvas/wayland/mod.jhp) speaks the socket protocol, including
  xdg-shell, optional decorations, fractional scale and buffer releases.
  On compatible systems Vulkan draws directly into a linear XR24 DMA-BUF
  using the driver's row pitch. Devices without a renderable linear image
  can use a GPU transfer into a buffer with a 256-byte-aligned stride.
  Two slots alternate after compositor release.
  Import or allocation failure falls back to mapped readback and `wl_shm`.
  The client submits buffers directly without a Vulkan WSI swapchain.
  GPU completion is synchronous. The maximum target is 8192×8192 device
  pixels, subject to device limits.

The unmodified Nanum Gothic Regular and Bold files are from
[Google Fonts](https://github.com/google/fonts/tree/main/ofl/nanumgothic),
copyright NHN Corporation, under the [SIL Open Font License](assets/OFL.txt).

## Verify

Use `jihoop test --list` to see every case and its location in the [default](tests/main.jhp) and [optional](tests/optional.jhp) groups.
Read the setup and expectations with `jihoop test --show unit/focus`.
Run `jihoop test unit/focus` for just that case or `jihoop test unit` for the group.

| Command | What it checks |
| --- | --- |
| `jihoop test` | Input packets, focus, parsing both fonts, shader reproducibility, package import and native cross-builds. No display or GPU needed. |
| `jihoop test smoke/canvas smoke/bgra input/raw` | Standalone canvas, BGRA updates and physical key forwarding. |
| `jihoop test input/wake wayland/keyboard wayland/strokes wayland/clipboard` | Keymaps, repeats, descriptor readiness and clipboard pipes over local sockets. |
| `jihoop test unit/text wayland/text` | UTF-8 lifetimes, composition, focus, input purpose and cursor updates. |
| `jihoop test wayland/stride` | Visible width and padded row stride in a DMA-BUF request. |
| `jihoop test dmabuf/image dmabuf/alpha` | Render to one linear allocation, sample it on a second Vulkan device, check XR24 and AR24. Requires a compatible GPU. |
| `jihoop test dmabuf/device` | Match a Vulkan GPU to `JIHOOP_GUI_DRM_NODE` (default `/dev/dri/renderD128`) and render after closing the fd. |
| `jihoop test headless/shm` | Run the window on a private jway output. Compare actual frames with both snapshots and replay pointer, keyboard, move and resize operations. Requires Vulkan and the sibling jway repository. |
| `jihoop test headless/dma` | Repeat the interaction through the optional EGL build of jway and require DMA-BUF presentation after every resize. |
| `jihoop test dmabuf/stride` | Compare every exported pixel across resizes using the EGL importer in the sibling jway checkout. Requires EGL, GLES 2 and a GPU with linear DMA-BUF support. |
| `jihoop test selection/utf8` | Exchange Korean text and a 256 KiB selection between two Wayland windows on jway. Requires Vulkan and a sibling jway checkout. |
| `jihoop -C ../image test decoder/invalid codecs` | Check file and memory decoding in the sibling image repository. |
| `jihoop test images` | Check RGBA, scaling, crops, lifetime and file pixels with Vulkan. |
| `jihoop test images/player` | Check frame timing and texture reuse without a display. |
| `jihoop test viewer/playback` | Compare GIF frames while cropping and resizing on jway. Requires Vulkan and a sibling jway checkout. |
| `jihoop test viewer/resize` | Open a PNG and toggle cropping across a resize on jway. Requires Vulkan and a sibling jway checkout. |
| `jihoop test smoke` | Offscreen Vulkan pixels, batching, 150% scale and readback. |
| `jihoop test snapshots` | Reproduce both themes at both optimization levels. |
| `jihoop test display/wayland` | Connect to Wayland. Use `display/shm` for shared memory. |
| `jihoop test shaders` | Both generated modules with SPIRV-Tools' `spirv-val`. |
| `jihoop test abi` | Vulkan sizes, alignments and field offsets against the installed C headers. Requires `cc` and Vulkan headers for this test only. |

Set `VK_INSTANCE_LAYERS=VK_LAYER_KHRONOS_validation` with the layer
installed to check API usage during `jihoop test smoke`. Set `VK_DRIVER_FILES`
to a driver's ICD JSON file to test a specific implementation.
