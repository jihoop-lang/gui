# Render the landscape without a display

Use Git and a [Jihoop build from main](https://github.com/jihoop-lang/jihoop/tree/main).
The project tasks were added after `v0.19.0`. In the gui checkout, use
glibc 2.34 or later and a Vulkan 1.1 driver. Mesa lavapipe can render in software.
To install the example with `jihoop install gui`, see [Run the landscape](window.md#run-the-landscape).

## Compare both bitmaps

```sh
jihoop fetch
jihoop build --offline
out/hello --snapshot
```

Open `out/dark.bmp` and `out/light.bmp`. In a Wayland session run `out/hello`, move focus with Tab and press Enter. For a smaller example try `jihoop run examples/counter.jhp`.

![Dark landscape from the offscreen render](@/hello.png)

[Landscape source](@/hello.jhp) · [Counter source](@/counter.jhp) · [Troubleshooting](troubleshooting.md)
