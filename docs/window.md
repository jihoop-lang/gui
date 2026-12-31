# From a blank window to a frame

![Light landscape with two controls](@/light.png)

## Choose the lightweight canvas

Use `import gui as ui` for text, images and direct drawing. Add
`import gui.widgets as widgets` for layout, controls and text fields.
Both use the same window and the same frame. The server is optional.

For Vulkan and Wayland alone, add
[canvas](https://github.com/jihoop-lang/canvas)
with `jihoop add canvas git https://github.com/jihoop-lang/canvas.git branch main`
and use `import canvas as ui`. When mixing libraries, keep all canvas pins
on one commit. Replace imports of the old private `gui.vulkan` and
`gui.wayland` modules with their `canvas` counterparts.

## Run the landscape

Use Git and [Jihoop 0.30.0](https://jihoop-lang.github.io/jihoop/#install) or later.
The runtime requires x86-64 or AArch64 Linux with
glibc 2.34 or later and a Vulkan 1.1 driver. A software Vulkan
device such as Mesa lavapipe also works. No C compiler, shader compiler,
Vulkan SDK, or system font package is needed to run the examples.
Layout-aware keyboard input and its tests also use `libxkbcommon.so.0`.

Install the file browser, landscape and fonts together.

```sh
jihoop install gui
gui --landscape
```

The catalog selects `jihoop install https://github.com/jihoop-lang/gui.git --branch main`.
To install your own checkout, run `jihoop install .` in it.

For a local build, fetch the locked dependencies once before building
offline. With sibling checkouts, you can use
`jihoop fetch --locked --local canvas ../canvas --local compress ../compress --local image ../image --local tui ../tui` instead.

```sh
jihoop fetch --locked
jihoop build --offline
out/hello
```

Click either button, or use Tab, Shift+Tab or the arrows to move focus.
Space and Enter activate the focused control. Esc closes the window.
**Next scene** cycles through a coastal train, a lighthouse and power lines.
Use **Daylight** and **Night** to see the same view by
[day](../examples/light.png) or [night](../examples/hello.png).
[The renderer](../examples/landscape.jhp) draws everything from the sky and
sea to the paper grain in Jihoop. The [counter](../examples/counter.jhp)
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

## Draw in your own project

Run `jihoop add gui` in your project to lock a commit from `main`.

Commit `project.jhp` and `jihoop.lock` together. Import the
[module](../mod.jhp) with `import gui as ui`. If your application uses
bundled fonts, add `pub fn resources() = [tree("@gui/assets", "assets")]`
to `project.jhp`. Both `jihoop stage` and `jihoop install` copy fonts
from the locked gui commit. For a local build, run
`export JIHOOP_GUI_ASSETS="$(jihoop path gui)/assets"` in the project.

## Frame lifecycle

Keep a zeroed `ui.Window` at a stable address on one
thread. Call `ui.open(&w, title, width, height, argv + argc + 1)` for a
window or `ui.offscreen(&w, width, height)` for a display-free target.

Use `ui.open_app(&w, "org.example.notes", "Notes", width, height, argv + argc + 1)`
when a launcher or a compositor rule needs to recognize your app. Give it
the name of your desktop file without the `.desktop` suffix. The ID is in
place before the first frame. Files uses `io.github.jihoop-lang.files`,
the landscape uses `io.github.jihoop-lang.gui.landscape` and the image viewer
uses `io.github.jihoop-lang.image`.

After opening, `ui.set_title(&w, "Notes — 여행")` updates the visible title
without drawing a frame. Keep the ID stable as documents change.
`ui.set_app_id(&w, id)` is also available when using `ui.open`. Both setters
return `false` on an offscreen target or a closed window. Use UTF-8 without
NUL bytes, up to 4,000 bytes per string. IDs must be nonempty.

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
2. Start a frame with `ui.clear(&w, 0x191918)`. Use `ui.rect`, `fill`,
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
   share one instanced draw. `ui.capture(&w, "frame.bmp")` writes a
   top-down BGRA bitmap through the same Canvas function as the standalone
   renderer. `ui.capture_png(&w, "frame.png")` writes PNG at
   the same device resolution, converting premultiplied colors to straight
   alpha. Each API keeps its format regardless of the file extension. Both
   return `false` if capture or writing fails. A PNG larger than 64 MiB
   also fails. An existing file is replaced only after a complete write.
   `ui.read_pixels` returns borrowed device-pixel data valid until the next
   draw, resize or close.
4. Call `ui.wait` between frames or `ui.poll(&w, milliseconds)` for a timeout.
   `Redraw` exposes updated dimensions. `ui.input(&state, &bounds[0], n, event)`
   updates a zeroed `ui.Controls` in rectangle order and returns the activated
   index or −1. It handles focus traversal, key activation, hover, and a
   press and release on the same control. `activated` is a simpler press-only
   helper. `Key` represents controls, `Scan` reports remaining evdev key
   transitions, and `Scroll` uses 1/256 pixel units.
5. Check boolean results. `Quit` is a request to close the window.
   You can ask the user about unsaved edits and keep drawing if they
   cancel. `Failed` reports a display failure. When done, release labels
   with `ui.release`, then `ui.close(&w)`. The window owns its faces, atlas,
   GPU allocations, and display connection. Do not copy live owners.
