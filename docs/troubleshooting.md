# Troubleshooting

## Snapshots work but the window fails

Check `WAYLAND_DISPLAY` in the desktop session. Relative sockets live under `XDG_RUNTIME_DIR`. Try `JIHOOP_GUI_SHM=1 out/hello` to test shared memory presentation.

## Fonts disappear after moving the program

Point `JIHOOP_GUI_ASSETS` at the absolute path of the gui `assets` directory. For an application using bundled fonts, include `pub fn resources() = [tree("@gui/assets", "assets")]` in `project.jhp`.

[Render the landscape without a display](start.md) · [Reference](https://github.com/jihoop-lang/gui/blob/main/README.md)
