# Render the landscape without a display

In the gui checkout, use Jihoop, jbuild, glibc 2.34 or later and a Vulkan 1.1 driver. Mesa lavapipe can render in software.

```sh
jihoop fetch
jbuild build
out/hello --snapshot
```

Open `out/dark.bmp` and `out/light.bmp`. In a Wayland session run `out/hello`, move focus with Tab and press Enter. For a smaller example try `jbuild run examples/counter.jhp`.

[Troubleshooting](troubleshooting.md)
