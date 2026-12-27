# From a blank window to a frame

![Light landscape with two controls](@/light.png)

## Choose the lightweight canvas

For a compositor or another program that needs only windows, shapes and
textures, use the [canvas directory](../canvas/mod.jhp) from this checkout.
Run `jihoop add canvas path ../gui/canvas` and write
`import canvas as ui`. You can copy the directory on its own. It has no
other Jihoop dependencies or assets. It uses one white texel for solid
geometry and allocates no glyph cache.

The full gui adds text, emoji, controls, file decoding and GIF playback.
To keep the import unchanged, point the same dependency at `../gui` and
run `jihoop fetch`. Existing `import gui as ui` code still works. The standalone
`canvas` package is available from `v0.5.0`.

## Run the landscape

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
[light theme](../examples/light.png) and three landscape palettes are drawn
from the same Jihoop primitives. The [counter](../examples/counter.jhp)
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

## Draw in your own project

Run `jihoop add gui` in your project to lock a commit from `main`.
To use the published `v0.5.1` tag instead, run

```sh
jihoop add gui git https://github.com/jihoop-lang/gui.git tag v0.5.1
```

Commit `project.jhp` and `jihoop.lock` together. Import the
[module](../mod.jhp) with `import gui as ui`. If your application uses
`ui.bundled_font`, add `pub fn resources() = [tree("@gui/assets", "assets")]`
to `project.jhp`. Both `jihoop stage` and `jihoop install` copy fonts
from the locked gui commit. For a local build, run
`export JIHOOP_GUI_ASSETS="$(jihoop path gui)/assets"` in the project.

## Frame lifecycle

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
5. Check boolean results. `Quit` is a request to close the window.
   You can ask the user about unsaved edits and keep drawing if they
   cancel. `Failed` reports a display failure. When done, release labels
   with `ui.release`, then `ui.close(&w)`. The window owns its faces, atlas,
   GPU allocations, and display connection. Do not copy live owners.
