# Load images and play GIFs

Run `jihoop run examples/image.jhp` in this checkout to open the bundled
PNG. Pass a file with `jihoop run examples/image.jhp -- photo.jpg`.
Space switches between fitting the whole image and cropping the center
to fill the window. Esc closes it.

The standalone [image package](https://jihoop-lang.github.io/image/) decodes
PNG, JPEG, BMP, QOI, GIF and lossless WebP in Jihoop. No system image
codecs are needed. The viewer plays animated GIFs with a minimum delay of
10 ms per frame. Try `jihoop run examples/image.jhp -- tests/data/first.gif`.
Press **Enter** to pause or resume. **Right Arrow** advances one frame
and pauses. You can crop or resize the window while inspecting that frame.

Jihoop Files and the image viewer apply EXIF orientation to JPEG, PNG
and lossless WebP before fitting or cropping the photo. For example, a
landscape raster marked for a quarter turn appears as a portrait.

`ui.load_image` returns the first frame in stored orientation.
Load once after opening the window and reuse the handle across redraws.

## Draw a still image

```jihoop
let img = ui.load_image(&w, "photo.png")
if img.width == 0 { return 1 }
let ok = ui.clear(&w, 0x191918) &&
         ui.image(&w, img, ui.rect(20, 20, 400, 300)) && ui.present(&w)
ui.free_image(&w, img)
if !ok { return 2 }
```

- `ui.image_rgba(&w, width, height, data, bytes)` copies tightly packed,
  top-down RGBA8 with straight alpha. Supply at least `width * height * 4`
  bytes. This path needs no codec.
- Both loaders return a `ui.Image` with the original pixel dimensions,
  or zero dimensions on failure. Files are limited to 64 MiB. Each axis
  allows 1–8192 pixels within device limits.
- `ui.image` stretches the image to the destination in logical pixels.
  `ui.image_region(&w, img, src, dst)` scales a nonempty rectangle inside
  the source in **image pixels**. Linear filtering stays inside that crop.
- `ui.image_cover(&w, img, dst)` fills the destination at the original aspect
  ratio. It trims equal amounts from opposite sides, even fractions of a source
  pixel. Use this for a thumbnail or the viewer’s fill mode. All three
  drawing calls respect paint order, `clip` and `round_clip`.
- Handles belong to one window. `ui.free_image` invalidates all copies.
  Queued draws survive until the next `clear`. Closing the window releases
  all remaining images, including those still in the last frame.

## Update a BGRA frame

In either canvas or gui, start with `var img = zeroed(ui.Image)`.
Pass tightly packed top-down BGRA8 bytes with premultiplied color channels
to `ui.upload_bgra(&w, &img, width, height, data, bytes)`. You can reuse
the input immediately after the call.

An upload with matching dimensions updates the texture in place. Resizing
replaces it. Stale handles, handles from a different window and images
still used by a frame are rejected. Update after `ui.clear` and before
drawing. `ui.blit(&w, img, dst)` samples from the top left at integer
reductions. Halving the width samples columns 0, 2, 4 and so on.
Release the texture with `ui.free_image(&w, img)`.

## Convert straight RGBA8

With Jihoop 0.30.0 or later, convert an uncompressed, tightly packed frame
before calling `upload_bgra`. The converter accepts straight RGBA8 without
a header. Keep the original width and height. The output has the same
number of bytes and row order.

```sh
jihoop build --offline checked_bgra
out/checked-bgra frame.rgba > frame.bgra
jihoop test --offline -O3 checked
```

The [checked module](../pixels.jihoop) exposes
`convert(frame : &mut Bytes) : Bool ! State`. It checks for an empty or
partial pixel buffer before making any writes. A valid frame converts
in place. The command prints only complete frames to standard output.
The tests compare all 65,536 color and alpha pairs against integer
division. With a Vulkan device, `jihoop test --offline snapshots/checked`
also checks the blended pixels.

The converter and Canvas use the same checked channel function.
When rendering a color font, GUI uses it to combine the coverage mask and
palette opacity. The [glyph compositor](../font/layers.jihoop) then blends
two pairs of channels. The tests compare both lanes with scalar division.

Replay the frame offset and glyph rounding proofs with the independent
verifier.

```sh
jihoop check --offline --cubical-proof out/pixels.jcube pixels.jihoop
jihoop check --offline --cubical-goals out/pixels.jgoals pixels.jihoop
jproof out/pixels.jcube out/pixels.jgoals
jihoop test --offline fonts/layers
jihoop check --offline --cubical-proof out/layers.jcube tests/layers.jihoop
jihoop check --offline --cubical-goals out/layers.jgoals tests/layers.jihoop
jproof out/layers.jcube out/layers.jgoals
```

### Time the CPU glyph blend

Run `jihoop run --offline -O3 testing/layers.jhp` with Jihoop 0.30.0.
Each trial blends four layers of 2,097,152 pixels at palette opacity 243.
The benchmark alternates the order of the two loops and compares every
result byte after each trial. On one shared x86-64 Linux host, 11 trials
gave a median of 141.9 ms with per-channel division and 81.1 ms with the
checked channel pairs. The timings exclude font loading, rasterization
and drawing the completed atlas.

## Share a linear DMA-BUF

To favor the GPU connected to an output, call `ui.prefer_drm(&w, fd)` on
a zeroed window before `ui.open` or `ui.offscreen`. Pass a DRM card,
lease or render node descriptor. The call records its device numbers and
leaves the descriptor with you. A true result means the node was identified.
The renderer checks [Vulkan DRM device properties](https://docs.vulkan.org/refpages/latest/refpages/source/VkPhysicalDeviceDrmPropertiesEXT.html)
and falls back to the usual device ranking if no visible GPU matches.
Check `ui.device(&w)` after opening.

Canvas and gui support single-plane DRM linear XRGB8888 and premultiplied
ARGB8888 on compatible Vulkan drivers. Check `ui.can_import_dmabuf(&w)`.
Set `fd`, `width`, `height`, byte `stride`, byte `offset` and `alpha` in a
`ui.DmaBuf`. Use `alpha=false` for XRGB. Import with
`ui.import_dmabuf(&w, plane)`, which returns a zero-sized image on failure.
The fd remains yours. Linux must support `DMA_BUF_IOCTL_EXPORT_SYNC_FILE`.

Draw the image with `ui.blit` or `ui.image`. Vulkan samples the allocation
directly and checks the implicit write fence on each use. Keep the contents
stable through presentation and any replay. Use `ui.free_image` when done.
Only `ui.read_dmabuf(&w, img, dst, bytes)` requests a packed BGRA copy of
the source. Imported images cannot be overwritten by `ui.upload_bgra`.

On an offscreen window, `ui.export_dmabuf(&w, slot)` creates a renderable
XR24 target for slot 0 or 1. Check for a negative fd. Give the returned fd
and stride to the display and close your fd after import. Start each frame
with `ui.clear`, draw and finish with `ui.present_dmabuf(&w, slot)`. The GPU
has finished when this succeeds. Wait for the display to release a slot
before reusing it. Re-export both slots after resizing. These calls fail
when the device cannot render directly into a suitable linear image.

## Fit and play

`ui.fit_image(width, height, box)` centers an image
inside a rectangle and preserves its proportions. For playback, see the
[viewer](../examples/image.jhp). Assign the result of
`image.open_oriented(path, max_pixels)` or
`image.open_bytes_oriented(data, bytes, max_pixels)` to `sequence` on a zeroed
`ui.Playback`. Use `image.MAX_PIXELS` for the default limit. To keep the
stored orientation, use `image.open(path)` or `image.open_bytes(data, bytes, max_pixels)`.
The player owns this sequence. Call
`ui.play_frame(&w, &player, now)` before drawing `player.current`.
Use monotonic milliseconds. `ui.frame_wait(&player, now)` returns the
delay until the next frame, zero when due, or −1 for a still image.
You can skip hidden players. If a later frame fails, `ui.play_frame`
returns false and stops playback. You can still draw `player.current`.
The viewer prints a warning and lets you crop or resize the last good
image until you close the window. It then exits with status 3. Call
`ui.free_playback(&w, &player)` before closing the window.
