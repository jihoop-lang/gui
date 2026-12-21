# Working on gui

Read [the workspace guide](../.github/AGENTS.md). Keep protocol and Vulkan
resource ownership on the main thread. Use Jihoop for the display wire
protocols, input, text layout, glyph rasterization, rendering and SPIR-V.
Keep application choices in examples. Expose the public interface in
mod.jhp. Keep Linux system calls in libjihoop and general operations in std.

Run `./dev test` for portable component tests and both native builds.
Run `./dev smoke` for Vulkan and display integration. Check `./dev shaders`
with SPIRV-Tools and enable the Khronos validation layer for pipeline changes.
Keep asset license files with their fonts.
