# Render the landscape without a display

Use Git and [Jihoop 0.21.0](https://jihoop-lang.github.io/jihoop/#install) or later.
The example in the gui checkout needs glibc 2.34 or later and a Vulkan 1.1
driver. Mesa lavapipe can render in software.
To install the example with `jihoop install gui`, see [Run the landscape](window.md#run-the-landscape).

## Compare both bitmaps

```sh
jihoop fetch
jihoop build --offline
out/hello --snapshot
```

Open `out/dark.bmp` and `out/light.bmp` to compare the coastal line in both
lighting conditions. In a Wayland session run `out/hello`. Use Tab to focus
**Next scene** and press Enter to move on to the lighthouse. Resize the
window to see the composition adapt. For a smaller example try
`jihoop run examples/counter.jhp`.

![Dark landscape from the offscreen render](@/hello.png)

[Landscape source](@/landscape.jhp) · [Window source](@/hello.jhp) · [Counter source](@/counter.jhp) · [Troubleshooting](troubleshooting.md)
