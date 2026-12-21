# gui 0.1.0

[한국어](README.ko.md) · [Example](examples/hello.jhp)

A single-window canvas written in Jihoop for Linux. It requests a Vulkan
device through SDL3 and checks the selected driver. SDL's GPU renderer
draws rectangles and textures. Pango and Cairo shape and rasterize UTF-8
on the CPU once per prepared label. The label stays on the GPU for reuse.

![The Korean greeting in the dark theme](examples/hello.png)

## Run

Use Jihoop 0.10.0 with its matching standard library, glibc 2.34 or later,
SDL 3.4 or later, PangoCairo, a Vulkan driver and a Wayland or X11 display.
Install Noto Sans CJK KR for the Korean example. No C build tools are needed.
The driver uses the sibling compiler or the command on PATH. Set
`JIHOOP` to an absolute path to choose another build.

```sh
./dev
out/hello
```

Click the button or press Space to switch themes. Resize the window to
recenter the content. Press Esc or close the window to quit.

## Use in another project

Run `jihoop add gui path ../gui` in a sibling project and use `import gui`.
The example imports the same [package entry](mod.jhp) by relative path.

- Zero a `gui.Window` and call `gui.open(&w, title, width, height, false)`.
  Keep the window at a stable address on the main thread. Use one live
  window per process. The last argument hides the window for testing.
- Prepare a zeroed `gui.Label` with `gui.prepare(&w, &label, font, text)`.
  Font descriptions use Pango syntax such as `Noto Sans CJK KR Bold 24px`.
  Replacing a label keeps the old texture on failure.
- Draw with `clear`, `fill`, `rounded`, `clip`, `unclip` and `text`, then
  `present`. Colors are opaque 0xRRGGBB. Coordinates are integer pixels
  from the top left. `contains` excludes the right and bottom edges.
- Draw a `gui.Button` with `gui.button` and pass the same bounds to
  `gui.activated`. A left click inside activates it. The focused button
  also responds to Space or Enter. The application assigns focus.
- `gui.wait(&w)` sleeps until a redraw, key press, left click, close or error.
  Read the new dimensions on redraw. Handle shortcuts in the application.
- Check boolean results. Release each label once with `gui.release(&label)`
  before `gui.close(&w)`. Avoid copying live handles.

This version handles key presses. IME composition, a widget tree,
automatic layout and a glyph atlas are outside this version. SDL owns the swapchain and shaders.

## Verify

`./dev test` runs display-independent tests at both optimization levels
and cross-builds for AArch64. `./dev smoke` needs a display and Vulkan.
It resizes a hidden window, replays SDL events and saves two framebuffer
captures in `out/dark.bmp` and `out/light.bmp`.
