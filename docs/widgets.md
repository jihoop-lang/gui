# Widgets and layout

Run `gui` to explore the current directory. Type part of a filename,
use the arrow keys to move through the matches and press Enter to open a
folder or expand a preview. Drag either divider to resize a pane.

![Jihoop Files showing the folder tree, file table and a landscape preview](@/explorer.png)

[Iris light theme](@/explorer-light.png)

## Try the file browser

After [installing gui](window.md), pass a folder or a file. A file argument
opens its parent directory with that item selected.

```sh
gui .
gui --pick .
gui --files --snapshot files.bmp .
gui --files --snapshot files.png .
gui --files --light --snapshot files-light.png .
```

The default Iris theme is dark. Use `--light` to start with the matching
light theme, including offscreen captures. Use `--theme` to choose a
[preset or theme pack](themes.md). Press Shift+F5 to reread the selected pack.

The browser reads files without changing them. In chooser mode,
`--pick` writes the selected regular file's absolute path and a newline
to standard output, then exits. Closing without a choice writes nothing.
The snapshot command uses the offscreen Vulkan backend. A filename ending
in `.png` in any letter case selects PNG. Other filenames keep the BMP
format. Choose an output path you can replace. The command waits for the
preview to load before it saves the frame.

| Action | Control |
| --- | --- |
| Search this folder | Ctrl+F |
| Edit the path | Ctrl+L, then Enter |
| Go back or forward | Alt+Left or Alt+Right, or the arrow buttons next to Up |
| Move up or reload | Alt+Up or F5 |
| Show hidden files | Ctrl+H or the View menu |
| Sort | Name, Size or Recent |
| Open a folder or expand a file | Enter or double-click |
| Copy the selected path | Copy path, or Ctrl+C without a text selection |
| Change theme | View, then Light theme or Dark theme |
| Close a popup, leave path editing, clear a query or exit | Escape |
| Show keyboard shortcuts | F1 |

Back and Forward reopen a folder with its search text and selected item.
Each window remembers up to 32 visits, including the current folder. The
[history](../examples/history.jhp) stays in memory. Refreshing the current
folder leaves the forward list intact. Opening a different folder after
going back replaces that list. If a folder is unavailable, the current
folder stays open and you can retry.

The [file browser](../examples/explorer.jhp) uses a [background worker](../examples/files.jhp)
for directory scans and previews. A newer request replaces a pending one.
The event loop polls the completion pipe alongside Wayland, and only the
window thread uploads images. The browser lists up to 100,000 entries per
directory. A text preview reads up to 8 KiB and shows up to 120 lines
in Jihoop Gori Mono so columns of code stay aligned.
Images are limited to 16 MiB of input and 12 million decoded pixels.
The preview follows EXIF orientation for JPEG, PNG and lossless WebP.
Animated images show their first frame. Links and special files in the
directory list stay unopened.

## Start with a counter

Add gui and its bundled fonts as described in [Your first frame](window.md).
Use `import gui.widgets as ui` in your own project. The [counter in the
checkout](../examples/actions.jhp) uses a relative import and runs with
`jihoop run examples/actions.jhp`.

```jihoop
import gui.widgets as ui

type Action = Add | Reset

fn counter(h: *ui.Host(Action), n: *i64) -> *ui.View {
    ui.shortcut(h, '0', 0, Reset)
    let value = ui.heading(h, format(h.frame, *n))
    let buttons = ui.row(h, [
        ui.button(h, 1, "Reset", Reset),
        ui.accent(ui.button(h, 2, "Add", Add)),
    ])
    ui.center(h, ui.column(h, [ui.center(h, value), buttons]))
}

fn update(n: *i64, action: Action) {
    match action {
        Add => { *n += 1 }
        Reset => { *n = 0 }
    }
}

fn main(argc: i64, argv: **u8) -> i64 {
    var n = 0
    ui.run("Counter", 420, 280, argv + argc + 1, &n, counter, update)
}
```

`ui.run` opens a window, loads the bundled fonts, delivers typed actions and
waits for input between frames. Tab and Shift+Tab move focus. Enter and
Space activate buttons. Both the Reset button and the 0 key send `Reset`.
An unhandled Escape closes the window.

For a distinct application ID, replace the last call with
`ui.run_app("org.example.counter", "Counter", 420, 280, argv + argc + 1, &n, counter, update)`.
The first argument stays the same across locales and window title changes.

## Build a view

Construct a new tree on each frame. Give every interactive view, scroll
area and popup a positive, unique integer ID. Keep an ID attached to the
same logical control when its position changes. Reusing a view twice in
one tree or giving two controls the same ID makes `layout` fail.

- `row` and `column` measure children before distributing space.
  `size` sets a preferred width and height. Zero means natural size.
  `minimum` requests lower bounds, and `grow` assigns a share of spare
  space. A very small parent can shrink children below their minima.
- `spacing` controls gaps, `padding` moves content inward and `space`
  takes spare room. `center` fits a child to its preferred size.
  `grid` shares space across equal tracks. `stack` paints children in order.
- `panel` supplies a background. `split` remembers the divider in logical
  pixels. Drag it or focus it and use Left and Right. `scroll` clips tall
  content. The wheel and the scrollbar move the viewport.
- `button`, `shortcut`, `menu` and `dialog` use the same action type.
  A menu anchors to a control ID. A dialog centers its body and dims the
  base. One popup can be active per host. Focus stays inside until the app
  dismisses the popup and rebuilds the base.
- Use `ui.role` to associate a control with its own paint rules.
  Use `ui.themed` for one subtree or `ui.skinned` for a [custom painter](themes.md).
- `ui.dark()` and `ui.light()` return editable Iris themes with a violet accent.
  `gui.design` provides the matching dark colors and `LIGHT_*` constants for
  custom drawing. Default controls and panels have a 10 logical-pixel radius;
  row highlights are slightly tighter. Set `theme.radius` to zero for square corners. Set `h.theme`
  before constructing a view. `font`, `accent`, `muted` and `disabled`
  modify individual controls.

To set a label or button caption in a different face, load it once for
the window, then use `ui.with_face(ui.label(h, line), mono)`. The file
browser gets `mono` from `g.mono_font(w, envp, false, false)`. Layout and
drawing use that face even when the line ends in an ellipsis. `ui.font`
still sets the size. Passing `null` to `with_face` restores the host's
regular or bold face.

## Add icons

Import `gui.icons as icons` alongside `gui.widgets as ui`. Use
`ui.with_icon(ui.button(h, 3, "Add", Add), icons.Add)` for a labeled
button or apply `with_icon` to a label. Layout reserves space for the
symbol and gap. A narrow button can show its symbol alone.
The [counter](../examples/actions.jhp) uses the same action whether the
label fits or not.

Set `item.icon = ui.Symbol(icons.Terminal)` for a list or table row.
The built-in `Folder`, `Document` and `Photo` choices use the same drawing
code. Labels in rows shorten at character boundaries as columns shrink.
When upgrading from 1.0, include `ui.Symbol(icon)` in exhaustive matches
on `ui.Icon`.

## Filter a list

The app owns the filter, the order of rows and the selected ID. The host
keeps input focus, scroll offsets and the pressed item stable as the model
changes. A release over a different row cannot open it.

```jihoop
import gui.widgets as ui

type Action = Filter | Select(i64) | Open(i64)

fn choose(id: i64) -> Action { Select(id) }
fn open(id: i64) -> Action { Open(id) }

fn picker(h: *ui.Host(Action), query: *ui.Field,
          rows: []ui.Item, selected: i64) -> *ui.View {
    let field = ui.text_field(h, 10, query, "Search", Filter)
    let list = ui.list(h, 11, rows, selected, choose)
    ui.results(field, list)
    ui.on_open(h, list, open)
    ui.column(h, [field, ui.grow(list, 1)])
}
```

Allocate `query` once with `ui.field(arena, 512)`. The limit counts UTF-8
bytes. On `Filter`, read `ui.value(query)` and rebuild the matches.
`ui.results` keeps typing in the field while Up and Down change selection.
Enter or a double-click emits `Open(id)`. `ui.single_click` activates a
sidebar on the first click. Use `ui.submit` for a field with its own
Enter action, such as the path bar.

While composing text, the field consumes Enter and Escape cancels just the
composition. In a dialog, press Escape again to close it. Ctrl+U clears the
whole field. Both Ctrl+U and `ui.set_value` cancel any unfinished composition
so a late IME commit cannot restore it.

Double-click a word to select it, then drag to extend the selection by
whole words. Triple-click to select the entire field. In a path such as
`chapter-초안.txt`, double-clicking `초안` leaves the hyphen and extension
outside the selection. Underscores stay inside names.

Ctrl+Left moves to the start of a word and Ctrl+Right moves to the end.
Hold Shift to extend a selection. Ctrl+Backspace and Ctrl+Delete remove
text to the same boundaries, or just the selection if one exists. The
caret stays outside combining sequences and joined emoji.

Select text with Shift and the arrow keys. Ctrl+C or Ctrl+Insert copies
the selection. Ctrl+X or Shift+Delete cuts it. If the clipboard refuses
the copy, the selection and text stay in place.

After Ctrl+V or Shift+Insert, a field consumes Enter while it waits for the
clipboard. Press Enter again once the pasted text appears. Moving the caret,
changing the selection, editing the text or starting an IME composition
cancels the paste. Keep forwarding events so the field can discard the late
reply.

Ctrl+Z restores the previous text and selection. Ctrl+Shift+Z or Ctrl+Y
redoes the edit. Typing at the same caret in quick succession (up to one
second between keys) counts as one step. Each IME commit, cut, paste or
Ctrl+U is a separate step. Undoing and redoing never contact the clipboard.
If a paste is still pending, the first Ctrl+Z cancels that request. Both
shortcuts leave an active IME composition alone.

To add menu commands, check `ui.can_undo(field)` or `ui.can_redo(field)` and
call `ui.undo(field)` or `ui.redo(field)`. Update the model on `Changed`.
Cancelling a paste returns `Handled`, and an unavailable command returns
`Unhandled`. Each field keeps up to 32 edits. The saved text fits in twice
the field's byte limit or 4096 bytes, whichever is larger. A successful
`ui.set_value` starts a fresh history.

Create each row with `ui.item(id, title)`. Use a positive ID unique in that
model, and use zero for no selection. `list`, `table`, `tree` and `tabs`
share the item type. Fill `detail`, `trailing` and `icon` where useful.
Tree rows also use `level` and `branch`. Lists and tables draw only the
visible rows. `ui.visible(view)` returns the half-open range. Use
`ui.row_height` for a two-line list entry.

**Keep borrowed data alive.** Rows and their strings must survive until
the next `ui.begin`. For a short array literal use `ui.items(h, [...])` to
copy the row records into the current frame. Tabs do this automatically.
`format(h.frame, ...)` is useful for temporary labels. Keep fields alive
through host release, including while a paste is pending. Copy a field's
borrowed value before changing the field or sending work to another thread.

## Embed in an existing loop

Import `gui as g` alongside `gui.widgets as ui`. Open the window and load
fonts as in [Your first frame](window.md). Enable keyboard and text input
as described in [Controls and input](input.md). Create the host once with
`ui.host(Action, w, regular, bold, ui.dark())`.

1. Call `ui.begin(h, now_ms)` with monotonic milliseconds and construct
   the tree. Use `ui.request_focus(h, id)` during construction or
   `ui.focus(h, id)` after placement.
2. Clear the canvas and call `ui.layout(h, root, bounds)` with a logical
   `g.Rect`. Check the result. `ui.lookup(h, id)` exposes the placed
   `bounds` and `clip` until the next frame.
3. Call `ui.paint(h)` inside the open frame. It preserves the caller's clip.
   Use `ui.custom(h, id, data, draw)` for an application painter with
   signature `fn(*T, *g.Window, g.Rect) -> bool`. Keep `data` alive while
   drawing. `ui.picture` fits a texture to its assigned rectangle.
4. Present once for the entire scene. When every layer reports its changes,
   call `ui.report_damage(h)` before presentation and use `g.damage` for
   other layers. Omitting all damage calls repaints the whole scene.
   Pictures and custom painters default to changing every frame.
   `ui.version(view, token)` lets a stable image skip redraws if the token
   changes whenever the pixels do.
5. Combine `ui.wait_ms(h)` with other deadlines. A negative delay requests
   no timer. Pass events to `ui.event(h, e)`. Match `ui.Emit(action)` to
   update the model, `ui.Used` to stop propagation and `ui.Ignored` to
   continue host handling. Rebuild on `h.redraw`, a timer, resize or an
   application update. Handle window close and display failure in the owner.
6. Call `ui.release(h)` before closing the window. The app owns the fonts,
   textures, fields and model.

For a search overlay alone, call `ui.edit(field, w, event)` and
`ui.draw_field(w, field, box, face, pixels, hint, focused, theme)`.
Set `theme.transparent` for a field drawn over an existing background.
`Changed` reports a committed edit. A preedit is a temporary preview.
When dismissing a standalone overlay, call `ui.retire(field)`. Pass later
events through `ui.late_input(field, event)` before routing them to the next
target. A true result consumes a cancelled paste or an unfinished composition's
late reply. A new preedit, keystroke, click or focus gain starts fresh. A host
already does this when switching controls. Use `h.last_edit` or the standalone
edit result to report invalid text or a size limit.

If the field draws offscreen and a parent process owns the clipboard, call
`ui.edit_with_clipboard(field, event, send)`. Pass a named function or
an inline lambda for the `comptime` callback. It takes a
`ui.ClipboardRequest` and returns a boolean. It runs only for explicit
clipboard shortcuts. Keep edits and replies out of the callback.

- For `ui.CopyText(text)`, save the selected UTF-8 bytes before returning
  true. The field owns the bytes and may remove them immediately on cut.
- For `ui.RequestPaste`, return true only if you will deliver one later
  `g.Clipboard(data, bytes)` event. Use `g.Clipboard(null, 0)` if the request
  fails after acceptance. Send the event even if focus or selection changed.
- Return false to reject a request. The field reports `ui.PasteUnavailable`
  without changing the text.

Before activating a result by click or shortcut, check
`ui.can_submit(field)`. It returns false while a composition or a pending
paste can still change the query. See the [field tests](../tests/field.jhp)
for a callback and delayed replies.

For custom text rendering, measure a single-line label and pass a UTF-8 byte
offset to `g.caret_x(&label, byte)` to get its logical x position. A byte in
the middle of a composed glyph maps to the next placement. Keep the origin
inside the canvas and pass a horizontal offset to
`g.text_scrolled(w, &label, x, y, offset, ink)` for very long lines.
If `g.atlas_full(w)` is true, the next clear rebuilds the glyph atlas.
The widget host invalidates this frame and its successor to restore missing
glyphs even in otherwise unchanged views.

## Inspect a frame

Press F12 to outline the view under the pointer. The overlay shows its ID,
item, bounds and focus. Orange outlines show visible damage and violet
outlines show buffer repair for the last frame before opening the inspector.
The time and byte counts come from that same frame. Mint highlights show
current widget changes. `ui.inspect(h, x, y)` and `ui.changes(h)` expose the
same view information and logical change rectangles without the overlay.

Start a `ui.Tween` with `ui.start` and sample it in a builder with
`ui.animate(h, &tween)`. Choose `Linear`, `Smooth`, `EaseOut` or `Spring`.
`ui.request_frame(h, delay_ms)` adds a deadline. F11 pauses this clock while
the inspector is open. F10 advances it by 16 ms. For a separate compositor
clock, use `ui.sample` and `ui.retarget` with your own timestamps.

Use `jihoop test routing/reorder changes/rows` for display-free checks.
`jihoop test widgets/pixels` compares partial and full frames on Vulkan.
`jihoop test apps/explorer apps/pointer` also uses the sibling jway checkout
to launch a private headless display.
