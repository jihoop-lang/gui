# gui

Build a Jihoop app from widgets or draw directly with Wayland and Vulkan.

- [Draw a scene](start.md)
- [Examples](#examples)

## Guides

- [Widgets and layout](widgets.md) ![](@/jihoop/folder.svg) Build a counter, filter files and inspect a frame.
- [Themes and skins](themes.md) ![](@/jihoop/picture.svg) Make a theme pack and customize a control's size, painting and motion.
- [Your first frame](window.md) ![](@/jihoop/board.svg) Open a window, draw in paint order and capture a bitmap offscreen.
- [Controls and input](input.md) ![](@/jihoop/typewriter.svg) Move focus with Tab, accept composed text and handle the clipboard.
- [Image viewer](images.md) ![](@/jihoop/picture.svg) Fit a texture to its bounds and schedule the next GIF frame.

## Examples

Browse files, compare two renders of the same landscape or try the smaller counter.

### File browser

![A folder tree, a file table and an image preview](@/explorer.png)

Run `gui` to browse the current directory. Press Ctrl+F to search or F12 to inspect the selected view. [Widgets and layout →](widgets.md)

### Dark landscape

![A dark landscape drawn by gui](@/hello.png)

The snapshot command writes this frame to `out/dark.bmp`. [Get started →](start.md)

### Light landscape

![Light theme and its two controls](@/light.png)

Switch themes with the focused button or inspect `out/light.bmp`. [Your first frame →](window.md)

### Counter

```sh
jihoop fetch
jihoop run examples/counter.jhp
```

Run from the gui checkout in a Wayland session. [Controls and input →](input.md)

## Resources

- [Troubleshooting](troubleshooting.md) Check the display socket, shared memory and font lookup.
- [image](https://jihoop-lang.github.io/image/) Decode still images and GIFs in memory.
- [jway](https://jihoop-lang.github.io/jway/) Drive windows on a private display.
- [GitHub ↗](https://github.com/jihoop-lang/gui) Browse the gui source, examples and test plan.
