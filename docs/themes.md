# Themes and skins

`gui.theme` loads a profile for each window. Apps can share settings while choosing their own layout and painting rules. Theme files contain JSON data. Custom drawing functions live in application code.

## Selection and reload

The first choice wins. The configuration directory is `XDG_CONFIG_HOME` when it is an absolute path, otherwise `~/.config`.

1. A name or path passed explicitly by the app
2. The app variable `JEM_THEME`, `JTERM_THEME` or `JWC_THEME`
3. `APP/theme.json` under the configuration directory
4. `GUI_THEME`
5. `gui/theme.json` under the configuration directory
6. The default `iris`

`APP` is the app ID. The `gui` app skips steps 2 and 3. Built-in names are `iris` and `light`. A choice containing `/` or ending in `.json` is a path. Other names resolve to `gui/themes/NAME/theme.json` under the configuration directory. A file containing only the `theme` key may select a built-in or installed name. Selectors cannot chain.

`--check-theme NAME|FILE.json` checks the shared fields, assets and the current app's options without a display. Check a shared file with each app that uses it. A failed reload preserves the active profile.

| App | Settings controlled by the app | Reload |
| --- | --- | --- |
| Files | Widgets, fonts and icons. Select with `--theme` | Shift+F5. F5 refreshes the folder. |
| [Jem](https://github.com/jihoop-lang/jem/blob/main/docs/appearance.md) | Tabs, toolbar, text width, syntax colors and terminal split | Alt+X → `reload-theme` |
| [jterm](https://github.com/jihoop-lang/jterm/blob/main/docs/themes.md) | Toolbar edge and order, search, scrollbar, cursor and ANSI colors | Ctrl+Shift+R |
| [JWC shell](https://github.com/jihoop-lang/jwc/blob/main/docs/themes.md) | Bar, dock, launcher, desktop widgets and transforms | Open Settings with Super+, and press F5. |

## Profile fields

The file limit is 128 KiB. Resolve relative paths from the theme file's directory. The loader picks the first available palette from `overrides.APP.base`, `base` and `iris`. It then applies the shared fields followed by the app's fields. Icons merge by name. A local part replaces the entire part of the same name. The app interprets the options object at `apps.APP`.

| Shared key | Values |
| --- | --- |
| `base` | Initial palette, `iris` or `light` |
| `controls` | Independent control options listed below |
| `name`, `light` | Display name of 1–128 bytes and a boolean indicating a light theme |
| `colors` | `#RGB` or `#RRGGBB` for the roles below |
| `gradients` | Top and bottom color pair for each of `background`, `surface`, `raised`, `accent`, `selected` and `hover` |
| `metrics` | `radius` 0–512, `pad` and `gap` 0–256, `font_size` 6–96, `row_height` 12–512, `border_width` and `ring_width` 0–16, `depth` 0–32 in logical pixels |
| `curve`, `metrics.motion_ms` | `linear`, `smooth`, `ease-out` or `spring`. Duration is 0–5000 milliseconds. Zero is immediate. |
| `font`, `mono_font` | Interface and monospace font paths |
| `icons` | Map [icon names](https://github.com/jihoop-lang/gui/blob/main/icons.jhp) to image paths. Each image can contain up to 262,144 pixels. Omitted symbols keep their built-in vectors. |

Control colors are `background`, `surface`, `raised`, `hover`, `selected`, `text`, `muted`, `edge`, `accent`, `on_accent`, `outline`, `ring` and `shadow`. The `colors` object also accepts the app roles `quiet`, `red`, `green`, `yellow`, `blue`, `violet` and `cyan`.

## Control options

`controls.field` selects the input frame. Use `outline` for the default, `underline` for a bottom rule or `plate` for the button treatment. The remaining options are independent booleans defaulting to `false`.

| `controls` key | Effect when enabled |
| --- | --- |
| `underline` | Draw a bottom rule on plates using `metrics.border_width`. |
| `flat_panels` | Omit panel depth and inner rings and use `edge` for the outline. |
| `raised_tabs` | Paint individual tabs as buttons and omit the shared separator. |
| `accent_thumb` | Use the accent color for the scrollbar thumb. |
| `highlight` | Lighten the top of controls without an explicit gradient. `surface` stays unchanged. |

## Part painting

`parts` and `overrides.APP.parts` each accept up to 128 names. Names are 1–128 bytes without `/`. The [widget](widgets.md) names are `gui.button`, `gui.tab`, `gui.row`, `gui.cell`, `gui.node`, `gui.field`, `gui.panel`, `gui.label`, `gui.picture`, `gui.divider` and `gui.thumb`. Assign a separate name to a widget with `ui.role`. The control ID and hit target stay intact.

- `layers` is a required array of 0–32 layers in paint order. An empty array leaves the background transparent. An unmatched part uses the default painter.
- `inset` holds the left, top, right and bottom content margins, each 0–4096 logical pixels.
- `ink` sets the text and icon color or maps states to colors. In increasing priority the states are `normal`, `accent`, `focused`, `selected`, `hover`, `pressed` and `disabled`. Colors can be hex values or control color roles.

| Layer key | Behavior |
| --- | --- |
| `fill` | Required. One color or a top and bottom pair. |
| `when` | A state other than `normal`. Prefix with `!` to invert it. Omit to draw unconditionally. |
| `inset`, `edge`, `size` | Apply the layer's own margins, then optionally restrict to `top`, `right`, `bottom` or `left`. Set `edge` and thickness `size` 1–4096 together. |
| `radius`, `stroke`, `opacity` | Corner radius 0–4096, stroke width 0–128 and opacity 0–100%. A zero stroke fills the shape. |
| `path` | Connect 2–32 coordinate pairs. Each axis spans 0–1000 across the layer. Use a solid color, positive stroke, zero radius and 100% opacity. |

## App API

- In `gui.widgets`, `ui.run` selects for `gui` and `ui.run_app` uses the supplied app ID. Both reload on an unhandled F5. For an embedded host, call `ui.load_theme` between frames.
- For app options, call `th.load` in a fresh arena, validate `profile.options` and assets, then call `ui.apply_profile`. An empty string means success. Keep the arena alive while referencing profile strings or JSON.
- Low-level apps stage icons and part rules with `th.prepare_icons` and commit both with `th.apply_icons`. Call `th.release_icons` on cancellation. Pass a bitwise combination of `th.HOVER`, `th.PRESSED`, `th.SELECTED`, `th.FOCUSED`, `th.DISABLED` and `th.ACCENT` to `th.part(w, name, box, style, flags)`. Stop on a false `ok`. When `styled` is true, draw the content inside `content` and keep the existing foreground if `ink` is negative.
- `ui.themed` scopes a style to a subtree. `ui.skinned` and `ui.WidgetSkin` support `measure`, `draw`, `icon` and app `data`. Return `ui.DefaultPaint` from `draw` to delegate to the rules and built-in painter, `ui.DrawContent` to delegate text and icons, `ui.Painted` when complete or `ui.PaintFailed` on error.
- Position children with `ui.stack` and `ui.at`. Use `ui.drag` to move or resize them. `ui.pose` applies rotation, lean and perspective to drawing and pointer input. Each branch supports one transformed layer. Combine operations with `compose` in `gui.effects` and pass the result to `ui.transform`. `ui.screen_bounds` and `ui.screen_clip` report screen coordinates.
- `gui.effects` draws `path`, `cubic`, `shadow` and `glow` directly into a window. Use `polygon`, `mask` and `blur` on an image from `bitmap` before `upload`. Release the bitmap with `free` and the texture with `gui.free_image`.

When migrating full `ui.Theme` literals, initialize with `ui.dark()` and change individual fields. If constructing a `canvas.vulkan.Batch` directly, zero-initialize `projection` for an untransformed batch.
