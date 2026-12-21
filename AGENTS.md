# Working on gui

Read [the workspace guide](../.github/AGENTS.md). Keep window and renderer
ownership on the main thread. Use SDL3's Vulkan GPU device explicitly.
Keep event decoding and drawing in the library and application state in
examples. Check the native layouts against the SDL3 headers before changing
the bindings. Run `./dev test` and `./dev smoke` on Linux with a display.
