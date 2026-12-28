# Focus, keyboard and clipboard

Run `jihoop run examples/counter.jhp` in the gui checkout. Press Enter to activate the right button and change 0 to 1. Press Tab then Enter to subtract one. Escape closes the window.

## Handle a button

Keep a zeroed `ui.Controls` across frames. The rectangle order defines the Tab order. Pass the same rectangles to drawing and input. From the [counter](../examples/counter.jhp) loop:

```jihoop
let choice = ui.input(&state, &bounds[0], 2, event)
if choice == 0 { n -= 1 }
if choice == 1 { n += 1 }
```

## Receive input and draw text

- For physical key forwarding, call `ui.enable_raw_keyboard(&w)` just after
  opening the window. Every press and release, including controls, arrives
  as `Scan(code, down)`. This mode and `ui.enable_keyboard` are mutually exclusive.
- Call `ui.enable_keyboard(&w)` after opening a window to receive
  `Stroke(code, mods)` for presses and repeats. This replaces the
  default `Key` and `Scan` events. Wayland supplies the XKB keymap and
  repeat rate. Printable codes are Unicode scalars. Backspace, Tab, Return
  and Escape use 8, 9, 13 and 27.
  Navigation keys, `HANGUL` and `F1` through `F12` use codes above Unicode.
  Test the `SHIFT`, `CTRL`, `ALT` and `SUPER` bits of `mods`.
- After enabling the keyboard, call `ui.enable_text_input(&w, ui.PlainText)`
  to use the compositor's `text-input-v3` input method. Terminals use
  `ui.TerminalText`. Call the same function again to change the purpose
  when focus moves between text and a terminal in one window.
  Report the insertion point with
  `ui.text_cursor(&w, ui.rect(x, y, width, height))` in logical pixels.
  Language shortcuts belong to the desktop. Keep handling `Stroke` for
  unconsumed keys, including when enabling text input returns false.
- Insert UTF-8 from `Commit(data, bytes)` exactly once. Draw
  `Preedit(data, bytes, begin, end)` temporarily at the insertion point.
  The cursor or selection uses byte offsets. A pair of −1 values hides
  the cursor. A zero-length preedit clears the composition. Copy the
  text before polling again if you need it for a later frame. The library
  does not send the contents of the application to the input method.

## Mouse and clipboard

- The left button emits `Click` and `Release`. Middle and right emit
  `MouseButton(button, down, x, y)` with numbers 2 and 3. Use
  `ui.modifiers(&w)` for the current modifier bits.
- `ui.copy_text(&w, data, bytes)` copies UTF-8 into window-owned storage.
  Wayland needs a serial from an input event. `ui.request_paste(&w)`
  starts one request. Consume `Clipboard(data, bytes)` before requesting
  another paste. Empty or unavailable data can have zero bytes.
  Check both boolean results. The limit is `ui.CLIPBOARD_LIMIT` (256 KiB).

## Polling and cell rendering

- `ui.poll_with_fds(&w, milliseconds, &watches[0], n)` waits for a window
  event or up to 32 caller-owned `libjihoop.linux.PollFd` entries made
  with `poll_fd`. `Wake(index, mask)` reports the first ready index and
  Linux poll flags. The caller handles reads, writes, hangup and closure.
- `ui.interface_font(&w, entries, bold)` selects IBM Plex Sans Regular
  or SemiBold. `ui.mono_font(&w, entries, bold, italic)` selects one of
  four IBM Plex Mono styles. A window shares each face until `ui.close`.
  Both calls return `null` if an asset is missing. Labels fall back to
  Nanum Gothic for missing glyphs and keep a common baseline.
- For a changing text grid, get Nanum Gothic explicitly with
  `ui.bundled_font(&w, entries, bold)`. Set `face`, up to two `fallback`
  faces and `pixels` on a `ui.CellFont`. Call
  `ui.cell_text(&w, style, rect, data, bytes, rgb)` once per UTF-8 cluster
  during a frame. It clips to the cell without retaining the input.
  Set `style.fallback[1] = ui.emoji_fallback(&w)` to enable color emoji
  for cells in this window and load a monochrome fallback when available.
  Color requires a compatible system font such as Noto Color Emoji and
  `libpangocairo-1.0.so.0`. Run `jihoop test emoji/clusters` to check both.
  See [the cell rendering test](../tests/cells.jhp).
