# Jihoop GUI development guide

## Widgets and input

Expose shared drawing through [mod.jhp](mod.jhp) and reusable controls
through [widgets.jhp](widgets.jhp). Support a standalone widget loop and a
host embedded in an existing frame. The application owns model updates,
control order and the actions it handles.

- Preserve focus by ID across list changes. Hit testing, keyboard traversal
  and activation must agree. A removed or reordered row must never cause
  a press to activate another item. See [widgets](docs/widgets.md).
- Distinguish physical keys, unconsumed strokes and IME messages. Copy
  borrowed text before polling again. Keep preedit out of the document
  and its undo history. Reject late clipboard replies after a focus
  change, edit or selection change. Use tui for glyph boundaries.
- Report the text cursor in logical pixels. Set the appropriate input
  purpose when switching between plain text and terminal controls.
  Leave language switching to the desktop.

## Rendering and assets

Describe a complete frame and damage both old and new bounds. Balance
clips before presentation. Label preparation must preserve the previous
label on failure. Remeasure after scale changes. Release labels and
playback state before closing their window. Keep bundled fonts and
[OFL.txt](assets/OFL.txt) together, including under `JIHOOP_GUI_ASSETS`.

[Image decoding](README.md#display-an-image) supplies straight RGBA8.
The renderer uses premultiplied BGRA8. Keep handles tied to their window.
Update textures after clearing and before drawing. Use monotonic time
for playback. Retain the last good frame on a later decoding error.

## Focused checks

After fetching the lock, select cases from [Verify](README.md#verify).
Core logic and font checks run without a GPU. Use the optional groups
only with the relevant driver, display or compositor available.

| Change | Cases |
| --- | --- |
| Layout and routing | `unit/focus`, `layout/ids`, `routing/reorder`, `routing/blur` |
| Editing and IME | `field/clusters`, `field/composition`, `field/paste_target`, `undo/composition` |
| Font parsing and advances | `fonts/parser`, `fonts/operators`, `fonts/fallback` |
| Offscreen Vulkan | `smoke/bgra`, `images/files`, `images/player`, `emoji/clusters` |
| Private jway display with Vulkan | `headless/shm`, `selection/utf8`, `viewer/late_error` |
| Hardware DMA-BUF | `dmabuf/image`, `dmabuf/alpha`, `headless/dma` with matching EGL support |

Use `jihoop build --offline` and `out/gui --files --snapshot out/files.png examples`
for a file browser image. This uses Vulkan without opening a window.

## Shared tools

Look for problems in dependencies even when only this project shows them.
When you copy a helper, rely on a private API, pack typed values into an
integer or rebuild arguments as text, reduce the problem to a small example.
Check the public API, the revision in use and other callers. Prefer an
existing operation and improve its examples if it was hard to find.

Canvas owns Vulkan, Wayland, clipboard transport and the presentation
buffers. Keep every Canvas pin on the same commit. The image package
owns file formats and compress owns shared bit streams. Check a shared
field change in Jem or jterm against the same gui revision.

Fix shared behavior in the component that owns it. Use the smallest useful
change here and test both the owner and the original workflow, including
boundaries and failures. Remove obsolete workarounds. If an upstream fix
is out of scope or its source is unavailable, report the reproducer, impact,
paths, proposed fix and when any remaining workaround can go.

Treat `.jihoop/deps` as a cache. Edit the source checkout. From the consumer
use `jihoop path NAME` to check resolution and `jihoop fetch --local NAME DIR`
to fetch a locked commit. Use `jihoop update NAME --local DIR` to select a
new local commit when intended. Verify the revision before testing.

## Tests and CI

Keep the entry, dependencies and resources in [project.jhp](project.jhp),
targets in [build.jhp](build.jhp) and repeatable jobs in [ci.jhp](ci.jhp).
Write scripts and helpers in Jihoop. Use `std.task` with separate arguments.
Register one file per topic with `pub import` in `tests/main.jhp` or use
`tests/optional.jhp` for groups that need extra tools. Use `std.testing` and
put shared helpers under `testing/`. Do not add private runners.

Give each `pub fn test_name` a stable ID, a short behavior description and
an observable expectation. Use `jihoop test --groups`, `jihoop test --list`
and `jihoop test --show GROUP/CASE` to choose cases. Run each new case by
ID and its group when relevant. Check affected script modes and arguments.
Write guides, default docs and examples in English. Put Korean translations
in `*.ko.md` or `docs/ko/`. Test behavior independently of each edition's
examples. Check changed links, examples and workflow commands.

In each checkout, read the README and local instructions, check Git status
and preserve local work. Reuse valid caches. Leave full suites,
installation sweeps and unrelated optional checks to CI unless requested
or needed to reproduce a failure. Push commits or tags only when authorized.
Report the commit or tag, local results and an Actions link. Leave CI,
deployments and releases running unless asked to monitor them.
