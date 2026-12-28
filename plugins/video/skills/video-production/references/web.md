# Web delivery

## Export and check

[Check rights and provenance](production.md#check-rights-and-provenance) before exporting. These commands omit audio, re-encode the video and disable automatic copying of global metadata. Use them only when permitted and verify required disclosures on both encodes and the poster.

Start with the approved master. Pick sizes using the displayed area, crop and audience. Use the following recipe for a **silent** 24 fps, 1920 × 1080, 30-second limited-range BT.709 SDR background. Confirm the color space first. [Setting the tags](https://ffmpeg.org/ffmpeg-filters.html#setparams) does not convert other material. Adjust the frame count, sizes, audio and quality to the brief. Run in a fresh writable output directory with `MASTER` set to the master file and `SKILL` to this skill directory.

```sh
TAGS='setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709'
ffmpeg -nostdin -v error -n -i "$MASTER" -map 0:v:0 -an -map_metadata -1 -vf "$TAGS" \
  -c:v libx264 -pix_fmt yuv420p -preset slower -crf 24.5 -g 120 \
  -movflags +faststart hero.mp4
ffmpeg -nostdin -v error -n -i "$MASTER" -map 0:v:0 -an -map_metadata -1 \
  -vf "scale=960:-2:flags=lanczos,$TAGS" \
  -c:v libx264 -pix_fmt yuv420p -preset slower -crf 25 -g 120 \
  -movflags +faststart hero-small.mp4
ffmpeg -nostdin -v error -n -i hero.mp4 -map 0:v:0 -frames:v 1 -update 1 frame-zero.png

python3 -B "$SKILL/scripts/verify_video.py" probe hero.mp4 --size 1920x1080 --fps 24 --frames 720 --silent-web
python3 -B "$SKILL/scripts/verify_video.py" probe hero-small.mp4 --size 960x540 --fps 24 --frames 720 --silent-web
```

[Fast start](https://ffmpeg.org/ffmpeg-formats.html#MOV_002fMPEG_002d4_002fISOMBFF-muxers) puts the index before the media. The verifier uses [ffprobe](https://ffmpeg.org/ffprobe.html), checks presentation timing, requires a single H.264 4:2:0 stream for `--silent-web`, checks the MP4 box order and decodes the complete video. Inspect the reported color tags against the approved master. Check motion, dark gradients, spray, dissolves and the wrap by eye at delivery size.

Use the decoded first frame for the poster. Encode it with the project's image pipeline, for example `magick frame-zero.png -quality 62 hero.avif` when ImageMagick has AVIF support. Compare AVIF and WebP at similar visual quality and test target devices. Keep the fallback available if the video fails. Match the crop, grade, object position and overlay so starting playback produces no flash. Reuse an approved poster if the public first frame and its treatment are unchanged.

## Load the poster first

A hero background is decorative. Keep the headline, search and page controls in HTML. Reserve the hero dimensions before images load. Measure whether the poster is the largest contentful paint candidate. If it is, [prioritize the poster](https://web.dev/articles/lazy-loading-video) with a matching high-priority image preload on pages that use it. Avoid requesting extra poster variants.

```html
<link rel="preload" href="/hero.avif" as="image" fetchpriority="high">
<video aria-hidden="true" muted playsinline loop preload="none"
       poster="/hero.avif" data-large="/hero.mp4" data-small="/hero-small.mp4"></video>
```

The markup deliberately leaves `src` unset. Without the playback code the poster remains useful. Do not preload the movie in the critical path.

1. After page load and an idle opportunity, check that the hero is visible and the tab active. Provide a scheduling fallback on browsers without an idle callback. Respect reduced motion, data saving and the project's policy for slow connections. Keep the poster when motion is disabled.
2. Assign a single appropriate source and call `play()`. Keep that choice on resize to avoid a second download. On a hidden tab or an offscreen hero, pause playback. Remember manual pause across scrolling, tab changes and resizing.
3. Handle rejected playback and the video element's later `error` event. Distinguish interruptions caused by your own pause or unload. On failure, mark the stream unavailable for this visit, remove `src`, call `load()` to restore the poster and hide inactive controls. Avoid retry loops.
4. Provide a keyboard-accessible page-level pause and resume control for continuous background motion. Keep it separate from the footage. Check [pause requirements](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) and [text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) on the brightest frames under the actual copy at phone, tablet and desktop crops. A nominal overlay percentage alone cannot establish readability.

## Choose storage and test the public response

Follow the site's delivery path. For a small, stable set of assets, use content-hashed URLs for both encodes and the poster. Only publish the delivery files. Keep source takes, lossless masters, prompts and review clips in project storage. For a growing media library or independent releases, use versioned object storage on a CDN with the same checks.

Confirm the correct MIME type, stable validators, byte lengths and cache policy. Long immutable caching belongs on URLs that change when the bytes change. Check a full GET, HEAD, conditional GET, and [byte ranges](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Range_requests) against the deployed media URL. Run against both encodes. Set `URL` to the exact URL from the rendered page.

```sh
curl -fsSI "$URL"
curl -fsS -D - -o /dev/null "$URL"
curl -fsS -D - -o /dev/null -H 'Range: bytes=0-1' "$URL"
curl -fsS -D - -o /dev/null -H 'Range: bytes=-64' "$URL"
```

Expect a 200 full response. For an endpoint designed to support ranges, require 206 and the exact `Content-Range` and byte count. Repeat warm and cold, including the two-byte Safari probe. Check 304 with a matching `If-None-Match` and 416 for an unsatisfiable range on a range-aware endpoint. Compare the served asset hash with the approved export.

If a static route returns the entire file for a range request, check the origin and CDN separately. On Cloudflare, the [Cache API](https://developers.cloudflare.com/workers/runtime-apis/cache/) can match range requests against a cached 200 response with `Content-Length`. Never cache a partial response under the full-file key.

## Verify playback and performance

- Compare repeated cold runs against the poster-only page under the same device and network settings. Record transferred bytes, first video request time, LCP and CLS. Check that search responds while the film downloads. A loading strategy alone cannot promise an unchanged score.
- Inspect the request log and selected source to confirm only one rendition is fetched. A missing performance entry during a live transfer or a cache hit is inconclusive. Test JavaScript off, reduced motion, data saving where supported, denied autoplay, initial fetch failure and interruption during playback.
- Observe at least two full cycles, including the final-to-first transition. Check actual displayed frames with [video frame callbacks](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/requestVideoFrameCallback) where available and inspect [dropped frames](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/getVideoPlaybackQuality). Test play, pause, scroll, restoration and a narrow crop. Distinguish local checks from live results.
