# Draw a native Jihoox window

A foreground app draws directly on the display. The same executable can
also run inside JWC. Both paths use a CPU image, Gori fonts and Jihoox
input. They have no Wayland, Vulkan or host font dependencies.

## Build System information

Use Jihoop 0.30.0 or later and a sibling
[Jihoox checkout](https://github.com/jihoop-lang/jihoox) whose SDK includes
`window.direct`. Run these commands in the GUI checkout.

```sh
jihoop fetch --locked
jihoop test --offline cpu info
jihoop -C ../jihoox build sdk --offline
JIHOOP_LIB="$PWD/../jihoox/out/sdk/lib" jihoop build info --offline -O3
```

The `info` target produces `out/info` and checks indexing with
`--static-safety`. In the guest image, install the program as `/bin/info`
and the fonts under `/assets/gui`. Keep the fonts and their `OFL.txt`
license together. The required files are `JihoopGori-Regular.ttf`,
`JihoopGori-Bold.ttf` and `JihoopGoriMono-Regular.ttf`. Include
`JihoopGoriMono-Bold.ttf` for a separate bold monospace face.

At `jihoox>`, enter `jihoox.run("/bin/info")` for English or
`jihoox.launch("/bin/info", ["--ko"])` for Korean. The app takes a snapshot
once per second. Managed memory counts pages available to the kernel's
allocator, so its total may be less than installed RAM.

| Action | Keyboard | Pointer |
| --- | --- | --- |
| Switch between overview and devices | Tab, Left, Right | Select a tab |
| Scroll in a small window | Up, Down, Page Up, Page Down, Home, End | Wheel |
| Pause or resume readings | Space | Select the status |
| Refresh once, even while paused | R | |
| Switch language and window title | L | Select the language |
| Close | Escape | JWC close button |

## Draw text

With `gui` in your project's dependencies, save this as `hello.jhp`.
Use the SDK path above and run
`jihoop build --offline --target jihoox -O3 hello.jhp -o out/hello`.

```jihoop
import gui.jihoox as g

fn main() -> i64 {
    var w = zeroed(g.Window)
    if !g.open(&w, "Hello") { return 1 }
    defer g.close(&w)
    var f = zeroed(g.Fonts)
    if !g.load(&f, "/assets/gui") { return 2 }
    defer g.unload(&f)
    var redraw = true
    while true {
        if redraw {
            let s = &w.surface
            if !g.clear(s, 0x101921) ||
                !g.text(s, &f, g.BOLD, 22, 20, 18, 0x82e6c4, "안녕하세요, Jihoox!") ||
                !g.present(&w) { return 3 }
        }
        var e = zeroed(g.Event)
        if g.next(&w, &e, -1) < 0 { return 4 }
        if e.kind == g.CLOSE || (e.kind == g.KEY && e.key == g.ESCAPE) { return 0 }
        redraw = e.kind == g.RESIZE
    }
    0
}
```

Keep the window and fonts alive on one thread. `RESIZE` replaces the
pixel storage. Read dimensions from `w.surface` after each resize.
`FOCUS` uses `e.key` for the active flag. `KEY` provides a key code and
modifiers for shortcuts, plus a separate nonzero Unicode scalar when
there is text. `POINTER` supplies coordinates, buttons and wheel steps.

## Share layout and drawing

Import `gui.cpu` for a host preview or a compositor. It uses the same
`Surface` and font methods without the target SDK. Call
`offscreen(&s, width, height)` and defer `release(&s)` for owned pixels.
Alternatively, `init` borrows writable words with a stride in pixels.

For one logical line, choose `REGULAR`, `BOLD`, `MONO` or `MONO_BOLD`
and a size from 1 to 128 pixels. `text` takes the line's upper left.
`measure`, `line_height` and `baseline` give pixel distances.
`caret` snaps a UTF-8 byte position to the start of its cluster. `hit`
maps a line-relative x coordinate back to a byte boundary. Tabs advance
to the next four-space stop. A Korean syllable uses two monospace cells.

Start each new frame with `clear`, draw the complete scene, then call
`damage` for each changed rectangle before `present`. Omitting damage
submits the entire image. System information only sends the meter or
cards whose readings changed. The first frame and resizes are always full.
