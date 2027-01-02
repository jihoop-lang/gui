# gui 2.0.0

[Manual](https://jihoop-lang.github.io/gui/) · [Korean](README.ko.md) · [Widgets](docs/widgets.md) · [Counter](examples/actions.jhp) · [File browser](examples/explorer.jhp)

Build native Wayland applications in Jihoop. Describe a view with rows,
columns, lists and dialogs. Give each control a stable ID and send typed
actions back to your application. Use `gui.widgets.run` to open a window or
embed a `Host` in a frame you already draw.

Use [themes and skins](docs/themes.md) to configure layouts, control rendering,
fonts, icons and motion. Select shared settings with `GUI_THEME` or choose
independently with `JEM_THEME`, `JTERM_THEME` and `JWC_THEME`.
Check a profile with `gui --check-theme`. In Files, select it with `--theme`
and press **Shift+F5** to reload it.

**Migrating to 2.0** · If you construct `widgets.Theme` with a full record
literal, start with `widgets.dark()` or `widgets.light()` and set the fields
you need. See the [API notes](docs/themes.md).

![Jihoop Files with its folder list and preview pane](examples/explorer.png)

[Light theme](examples/explorer-light.png) · `gui --files --light`

**Try the file browser.** Press **Ctrl+L** to edit a path and **Ctrl+F** to
filter the folder. **Alt+Left** and **Alt+Right** return to visited folders
with the search and selection restored. Press **F12** to inspect a frame. Use `gui --pick PATH`
to print a selected file path. **F1** opens the shortcut guide.

**Bundled fonts.** Widgets use Jihoop Gori and text previews use Jihoop
Gori Mono. Update the entire [assets directory](assets/) with the code.
This also applies to custom `JIHOOP_GUI_ASSETS` paths.
Use [shared icons](docs/widgets.md#add-icons) in buttons, labels and lists.
When upgrading from 1.0, add a case for `widgets.Symbol(icon)` if you match
every `widgets.Icon` variant.

## Run

Use Git and [Jihoop main](https://github.com/jihoop-lang/jihoop/tree/main).
The runtime requires x86-64 or AArch64 Linux with
glibc 2.34 or later and a Vulkan 1.1 driver. A software Vulkan
device such as Mesa lavapipe also works. No C compiler, shader compiler,
Vulkan SDK, or system font package is needed to run the examples.
Layout-aware keyboard input and its tests also use `libxkbcommon.so.0`.

Install the file browser, landscape and fonts together.

```sh
jihoop install gui
jihoop tool run gui
```

The catalog selects `jihoop install https://github.com/jihoop-lang/gui.git --branch main`.
To install your own checkout, run `jihoop install .` in it.

For a local build, fetch the dependencies from `main` before building
offline. With sibling checkouts, you can use
`jihoop fetch --local canvas ../canvas --local compress ../compress --local image ../image --local tui ../tui` instead.

```sh
jihoop fetch
jihoop build --offline
out/gui
```

Run `out/gui --files --snapshot out/files.png examples` for an offscreen
PNG of the file browser. Use `out/files.bmp` for a bitmap. Both commands
replace an existing snapshot only after writing the complete frame.
Open the landscape with `out/gui --landscape`. Click either
button or use Tab, Shift+Tab or the arrows to move focus.
Space and Enter activate the focused control. Esc closes the window.
**Next scene** cycles through a coastal train, a lighthouse and power lines.
Use **Daylight** and **Night** to see the same view by
[day](examples/light.png) or [night](examples/hello.png).
[The renderer](examples/landscape.jhp) draws everything from the sky and
sea to the paper grain in Jihoop. The [counter](examples/counter.jhp)
is a smaller starting point. Run it from the checkout with
`jihoop run examples/counter.jhp`.

- Run `jihoop build --list` for the file browser, landscape, counters and image viewer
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

Use `import gui as ui` for text, images and direct drawing. Add
`import gui.widgets as widgets` for layout, controls and text fields.
Both use the same window and the same frame. The server is optional.

For Vulkan and Wayland alone, add
[canvas](https://github.com/jihoop-lang/canvas)
with `jihoop add canvas git https://github.com/jihoop-lang/canvas.git branch main`
and use `import canvas as ui`. Use the same Canvas URL and branch
across your libraries to share one checkout. Replace imports of the old private `gui.vulkan` and
`gui.wayland` modules with their `canvas` counterparts.

Both GUI and Canvas from `main` expose `ui.capture(&w, "frame.bmp")`.
It saves the same top-down BGRA bytes in either library. Use GUI's
`ui.capture_png(&w, "frame.png")` for straight-alpha output.

## Use in another project

Run `jihoop add gui` in your project to follow `main`.

Commit `project.jhp`. Run `jihoop fetch` to refresh `main`. Import the
[module](mod.jhp) with `import gui as ui`. If your application uses
bundled fonts, add `pub fn resources() = [tree("@gui/assets", "assets")]`
to `project.jhp`. Both `jihoop stage` and `jihoop install` copy fonts
from the cached gui checkout. For a local build, run
`export JIHOOP_GUI_ASSETS="$(jihoop path gui)/assets"` in the project.

Keep a zeroed `ui.Window` at a stable address on one
thread. Call `ui.open(&w, title, width, height, argv + argc + 1)` for a
window or `ui.offscreen(&w, width, height)` for a display-free target.

For a transparent background start the frame with `ui.clear_alpha(&w, 0, 0.0)`.
Use ordinary RGB and an opacity from 0 to 1 for a tint. Labels and shapes
retain their own opacity. `ui.read_pixels` returns premultiplied BGRA8.
Try `jihoop run --offline examples/transparency.jhp` and place the
[example window](examples/transparency.jhp) over another app. Click or
press Space to cycle through five levels, use the left and right arrows
to step through them and press Esc to close.

To redraw only a changed area, call `ui.damage(&w, box)` after
`ui.clear` for each old and new bound, then describe the complete picture
and present. Omit damage to redraw everything. After a successful present,
`ui.visible_damage(&w)` reports the application's changes in buffer pixels.
`ui.buffer_repair(&w)` includes old changes that the chosen slot missed.
`ui.stats(&w)` counts rendered pixels, upload and copy bytes, and elapsed
nanoseconds. A new slot can need a full render even for a small update.

1. Load a TrueType face with `ui.load_font(&w, path)`. Prepare a zeroed
   `ui.Label` with `ui.prepare(&w, &label, face, 18, "Hello")`.
   Replacement leaves the old label usable on failure. Call `ui.measure`
   before reading a label's width, height or baseline after a scale change.
   To fit a measured line in a narrow space, use
   `ui.ellipsize(arena, &label, width)`. It copies the result into the
   arena, preserves character clusters and appends an ellipsis if needed.
   If even the ellipsis cannot fit, it returns an empty string.
2. Start a frame with `ui.clear(&w, 0x171922)`. Use `ui.rect`, `fill`,
   `rounded`, `stroke`, `line`, `text`, and `button` in paint order.
   Add `import gui.design as d` and `import gui.icons as icons` for shared
   colors and symbols. `icons.draw(&w, icons.Search, box, d.TEXT)` centers
   a 16 logical pixel symbol in the box and clips it at the edges.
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
Press **Enter** to pause or resume. **Right Arrow** advances one frame
and pauses. You can crop or resize the window while inspecting that frame.

Jihoop Files and the image viewer apply EXIF orientation to JPEG, PNG
and lossless WebP before fitting or cropping the photo. For example, a
landscape raster marked for a quarter turn appears as a portrait.

`ui.load_image` returns the first frame in stored orientation.
Load once after opening the window and reuse the handle across redraws.

```jihoop
let img = ui.load_image(&w, "photo.png")
if img.width == 0 { return 1 }
let ok = ui.clear(&w, 0x171922) &&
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
- `ui.image_cover(&w, img, dst)` fills the destination at the original aspect
  ratio. It trims equal amounts from opposite sides, even fractions of a source
  pixel. Use this for a thumbnail or the viewer’s fill mode. All three
  drawing calls respect paint order, `clip` and `round_clip`.
- Handles belong to one window. `ui.free_image` invalidates all copies.
  Queued draws survive until the next `clear`. Closing the window releases
  all remaining images, including those still in the last frame.

`ui.fit_image(width, height, box)` centers an image
inside a rectangle and preserves its proportions. For playback, see the
[viewer](examples/image.jhp). Assign the result of
`image.open_oriented(path, max_pixels)` or
`image.open_bytes_oriented(data, bytes, max_pixels)` to `sequence` on a zeroed
`ui.Playback`. Use `image.MAX_PIXELS` for the default limit. To keep the
stored orientation, use `image.open(path)` or `image.open_bytes(data, bytes, max_pixels)`.
The player owns this sequence. Call
`ui.play_frame(&w, &player, now)` before drawing `player.current`.
Use monotonic milliseconds. `ui.frame_wait(&player, now)` returns the
delay until the next frame, zero when due, or −1 for a still image.
You can skip hidden players. If a later frame fails, `ui.play_frame`
returns false and stops playback. You can still draw `player.current`.
The viewer prints a warning and lets you crop or resize the last good
image until you close the window. It then exits with status 3. Call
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
- For Ctrl+wheel zoom, keep a zeroed `ui.ZoomScroll` per pane. After
  enabling the keyboard, call `ui.zoom_scroll(&w, &zoom, event)` before
  normal scrolling. When it returns true, apply `zoom.steps` to your
  scale and consume the event. Up is positive and down is negative.
  Small deltas can yield zero steps while they accumulate. Each step
  takes 10 logical pixels, with at most eight steps per event. Forward
  `Leave` and `Focus(false)` to discard any remaining fraction.
- `ui.copy_text(&w, data, bytes)` copies UTF-8 into window-owned storage.
  Wayland needs a serial from an input event. `ui.request_paste(&w)`
  starts one request. Consume `Clipboard(data, bytes)` before requesting
  another paste. Empty or unavailable data can have zero bytes.
  Check both boolean results. The limit is `ui.CLIPBOARD_LIMIT` (256 KiB).
- `ui.poll_with_fds(&w, milliseconds, &watches[0], n)` waits for a window
  event or up to 32 caller-owned `libjihoop.linux.PollFd` entries made
  with `poll_fd`. `Wake(index, mask)` reports the first ready index and
  Linux poll flags. The caller handles reads, writes, hangup and closure.
- `ui.interface_font(&w, entries, bold)` selects Jihoop Gori Regular or
  Bold. `ui.bundled_font` returns the same face. `ui.mono_font(&w, entries,
  bold, italic)` selects one of four Jihoop Gori Mono styles. Each face
  includes Latin and modern Hangul. A window shares each face until
  `ui.close`. A missing file returns `null`.
- In Mono, a Hangul syllable spans two Latin cells. Labels join `!=`, `->`,
  `<-`, `<=`, `==`, `=>`, `>=` and `|>` while preserving both caret stops.
  The outline renderer reads simple two-glyph OpenType ligatures with
  matching advances. It leaves individual cell draws independent.
- For a changing text grid, set `face`, up to two `fallback`
  faces and `pixels` on a `ui.CellFont`. Call
  `ui.cell_text(&w, style, rect, data, bytes, rgb)` once per UTF-8 cluster
  during a frame. It clips to the cell without retaining the input.
- Call `ui.emoji_fallback(&w)` once to enable Gori Emoji in cells, labels
  and text fields. It returns `null` by default. A joined emoji such as
  👩🏽‍🔬 occupies two Latin cells in Gori Mono and moves as one character.
  A text selector (VS15) prefers the matching text face. An emoji
  selector (VS16) requests color, as in `☀️`.
  To accept user preferences, set
  `style.fallback[1] = ui.enable_emoji(&w, entries)` on the first call.
  For additional emoji, users can set `JIHOOP_GUI_EMOJI_FONT` to a TrueType
  outline file or opt into PangoCairo with `JIHOOP_GUI_SYSTEM_EMOJI=1`.
  Run `jihoop test emoji/clusters emoji/labels` to check both rendering paths.
  See [the cell rendering test](tests/cells.jhp).

## How a frame reaches the screen

- [Vulkan](https://github.com/jihoop-lang/canvas/blob/main/vulkan/mod.jhp) selects a graphics device, allocates images,
  buffers and descriptors, and records and fences each frame.
  [Jihoop shader code](https://github.com/jihoop-lang/canvas/blob/main/vulkan/shaders.jhp) emits SPIR-V words for an
  instanced triangle strip and an antialiased rounded-rectangle distance
  function. A premultiplied BGRA atlas holds white masks and color emoji.
- [TrueType](font/mod.jhp) reads `glyf` outlines, simple and composite
  glyphs, cmap 4/12, advances and basic kern pairs. It reads VS15 mappings
  from cmap 14 to preserve details like the check in `✅︎`. It flattens quadratic
  curves and accumulates nonzero winding coverage on eight subscanlines.
  The 2048×2048 atlas caches face, size and glyph combinations. When full,
  it resets at the next frame and labels refresh on use. A missing cell
  glyph may show a placeholder. A label that cannot fit can still fail
  preparation. Labels and cells compose modern Hangul jamo and common
  Latin accents. Both match entire emoji sequences with GSUB and paint
  the COLR v0 layers with the first CPAL palette. For emoji up to 32 device
  pixels, the renderer blends the layers at twice the target resolution
  before reducing the image to its final size. Complex script shaping,
  bidi, hinting and CFF are outside this version.
- [Wayland](https://github.com/jihoop-lang/canvas/blob/main/wayland/mod.jhp) speaks the socket protocol, including
  xdg-shell, optional decorations, fractional scale and buffer releases.
  On compatible systems Vulkan draws directly into a linear XR24 DMA-BUF
  using the driver's row pitch. Devices without a renderable linear image
  can use a GPU transfer into a buffer with a 256-byte-aligned stride.
  Two slots alternate after compositor release.
  Import or allocation failure falls back to mapped readback and `wl_shm`.
  The client submits buffers directly without a Vulkan WSI swapchain.
  GPU completion is synchronous. The maximum target is 8192×8192 device
  pixels, subject to device limits.

The six text faces and the color emoji font come from [Jihoop Gori](https://github.com/jihoop-lang/fonts)
and ship under the [SIL Open Font License 1.1](assets/OFL.txt).

## Verify

Use `jihoop test --list` to see every case and its location in the [default](tests/main.jhp) and [optional](tests/optional.jhp) groups.
Read the setup and expectations with `jihoop test --show unit/focus`.
Run `jihoop test unit/focus` for just that case or `jihoop test unit` for the group.

| Command | What it checks |
| --- | --- |
| `jihoop test` | Layout, routing, editing, file loading, bundled fonts, package import and cross-builds. No display or GPU needed. |
| `jihoop test smoke/bgra widgets apps` | BGRA updates, widget pixels and interaction in a private jway session. |
| `jihoop test smoke/typography smoke/arrow` | Mixed Hangul and Latin, operator ligatures and caret positions at 100%, 125% and 200% scale. |
| `jihoop -C ../canvas test input/raw input/wake wayland/keyboard wayland/strokes wayland/clipboard` | Keymaps, repeats, descriptor readiness and clipboard pipes over local sockets. |
| `jihoop -C ../canvas test queue/text wayland/text` | UTF-8 lifetimes, composition, focus, input purpose and cursor updates. |
| `jihoop -C ../canvas test wayland/stride` | Visible width and padded row stride in a DMA-BUF request. |
| `jihoop test dmabuf/image dmabuf/alpha` | Render to one linear allocation, sample it on a second Vulkan device, check XR24 and AR24. Requires a compatible GPU. |
| `jihoop test dmabuf/device` | Match a Vulkan GPU to `JIHOOP_GUI_DRM_NODE` (default `/dev/dri/renderD128`) and render after closing the fd. |
| `jihoop test headless/shm` | Run the window on a private jway output. Compare actual frames with both snapshots and replay pointer, keyboard, move and resize operations. Requires Vulkan and the sibling jway repository. |
| `jihoop test headless/alpha` | Place the opacity example over the counter on a private jway display. Compare blended pixels across keyboard, pointer and resize events. |
| `jihoop test headless/dma` | Repeat the interaction through the optional EGL build of jway and require DMA-BUF presentation after every resize. |
| `jihoop test dmabuf/stride` | Compare every exported pixel across resizes using the EGL importer in the sibling jway checkout. Requires EGL, GLES 2 and a GPU with linear DMA-BUF support. |
| `jihoop test selection/utf8` | Exchange Korean text and a 256 KiB selection between two Wayland windows on jway. Requires Vulkan and a sibling jway checkout. |
| `jihoop -C ../image test decoder/invalid codecs` | Check file and memory decoding in the sibling image repository. |
| `jihoop test images` | Check RGBA, scaling, crops, lifetime and file pixels with Vulkan. |
| `jihoop test images/player` | Check frame timing and texture reuse without a display. |
| `jihoop test viewer/playback` | Compare GIF frames while cropping and resizing on jway. Requires Vulkan and a sibling jway checkout. |
| `jihoop test viewer/inspect viewer/late_error` | Hold and step through GIF frames on jway and keep the last good image after a decoding error. |
| `jihoop test viewer/resize` | Open a PNG and toggle cropping across a resize on jway. Requires Vulkan and a sibling jway checkout. |
| `jihoop test smoke` | Offscreen Vulkan pixels, batching, 150% scale and readback. |
| `jihoop test theme skins effects` | Validate profiles, scoped styles, transforms, drag gestures and bitmaps. |
| `jihoop test appearance` | Check custom painting, theme switching and asset lifetime on Vulkan. |
| `jihoop test apps/theme_reload` | Check reload and recovery in Files on a private jway display. |
| `jihoop test snapshots` | Reproduce both themes, compare PNG and BMP captures, and check transparency and file replacement. |
| `jihoop test display/wayland` | Connect to Wayland. Use `display/shm` for shared memory. |
| `jihoop -C ../canvas test shaders` | Both generated modules with SPIRV-Tools' `spirv-val`. |
| `jihoop -C ../canvas test abi` | Vulkan sizes, alignments and field offsets against the installed C headers. Requires `cc` and Vulkan headers for this test only. |

Set `VK_INSTANCE_LAYERS=VK_LAYER_KHRONOS_validation` with the layer
installed to check API usage during `jihoop test smoke`. Set `VK_DRIVER_FILES`
to a driver's ICD JSON file to test a specific implementation.
