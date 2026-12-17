---
name: og-images
description: "Create and debug OG meta images (og:image), Open Graph tags, social link previews, and X/Twitter cards."
---

# OG Images

Start with the exact URL or page template, the intended audience, and the sharing surface. Match the work to the request.

- **Audit or troubleshoot.** Follow the delivery checks below before suggesting a fix. Keep research and audit requests read-only.
- **Design.** Review the brand rules and available assets. For options, vary the subject or composition and recommend the strongest at message size.
- **Implement.** Locate the existing metadata template or API, canonical URL builder, image pipeline, and page overrides. Work within the project's approval and deployment rules.

## Choose a subject that survives cropping

Prefer first-party images, artwork, or video frames cleared for social sharing. Choose one subject a reader can recognize without the title. Confirm the subject from the page or approved material before depicting a person, product, or place.

| Page | Starting composition |
| --- | --- |
| Home or service | Fill the frame with the actual work or its outcome. |
| Product or feature | Show the product in use or isolate one recognizable interaction without customer data. |
| Tool, guide, or report | Explain the main idea with a cutaway, process illustration, or simple chart. |
| Place or directory | Use a verified local scene or a locator map with one clear focus. |
| Article or profile | Choose an approved photo or a truthful topic image. Never invent a subject's likeness. |

For original artwork, specify the scene, focal point, framing, style, and exclusions. Generate clean artwork and add any approved mark from the real brand asset separately. Identify illustrative work where it could be mistaken for documentary evidence.

Use **1200 × 630** as a starting point for a wide image. A square center crop retains only the middle 630 pixels of its width. Keep the essential action there and leave expendable context at the edges.

Check the destination's current guidance, including [Meta's image recommendations](https://developers.facebook.com/documentation/sharing/webmasters/images) and [Google Discover](https://developers.google.com/search/docs/appearance/google-discover) when reusing the asset there. Distinguish platform requirements from design defaults and paid ad rules.

Put the headline in the metadata. [Apple's Messages guidance](https://developer.apple.com/documentation/technotes/tn3156-create-rich-previews-for-messages) explains how text in images can become unreadable. If the brief requires lettering, use the actual font and test one short line at thumbnail size. Keep a small brand mark fully visible or entirely outside tight crops.

## Review the export

Prefer an opaque JPEG for photography or PNG for graphic art. Rasterize vector sources when needed. Check the decoded format, dimensions, orientation, file size, and compression artifacts. Strip unnecessary metadata, especially GPS coordinates.

Show the full export beside a crop sheet. With ImageMagick 7, run the optional [preview helper](scripts/preview.sh) from the installed skill directory using a local image and a new PNG path.

```sh
sh scripts/preview.sh "/path/to/export.jpg" "/path/to/review.png"
```

The top row shows the original aspect ratio at 320 pixels wide and a 160-pixel square. The bottom row tests 2:1 and 16:9 center crops. Without ImageMagick, make the same crops with an available image library. Review the subject, contrast, legibility, and clipped details alongside the real title and domain. These crops do not predict any one app's layout.

## Connect the image to the page

Use the server-rendered head or static HTML. Resolve public URLs from the configured site origin. Exclude private details, tokens, and signed URLs from the tags and artwork. Escape dynamic values through the project's metadata API.

1. Set the four core [Open Graph properties](https://ogp.me/) using `property`. Give `og:title` a page-specific title, `og:type` the content type, `og:url` the public canonical URL, and `og:image` an absolute HTTPS image URL.
2. Place the preferred image first. Follow each `og:image` immediately with its own `og:image:type`, `og:image:width`, `og:image:height`, and `og:image:alt`. Derive the MIME type and dimensions from the export. Describe what is visible in the alt text.
3. Put the brand in `og:site_name` and useful supporting information in `og:description`. Set `og:locale` when known.
4. For a large X card, emit `<meta name="twitter:card" content="summary_large_image">`. Use `name` for `twitter:title`, `twitter:description`, `twitter:image`, and `twitter:image:alt`. Check that the rendered values match the intended preview, especially when a framework [inherits Open Graph fields](https://nextjs.org/docs/app/api-reference/functions/generate-metadata#twitter).
5. Choose a site-wide fallback that remains accurate for every inheriting page. Keep overrides synchronized with page updates and removals. Omit volatile claims such as prices or availability unless the image refreshes with the data.

## Verify delivery and isolate failures

1. Request the exact shared URL without cookies or JavaScript. Record redirects and inspect the initial HTML for missing tags, competing defaults, incorrect image order, escaping errors, or a private canonical URL.
2. Fetch the advertised image with an unauthenticated GET. Check the final status, MIME type, and decoded dimensions. A successful response can still contain a login or error page. Compare the served bytes with the reviewed export and account for any CDN transformations.
3. Test a page-specific override and a fallback when both exist. For a local build, check the configured public origin separately and request the corresponding local asset. Run the project's relevant checks.
4. If the page advertises the wrong image, trace template inheritance. If the image URL serves stale bytes, check the deployment and CDN. If both are correct, inspect crawler access, redirects, firewall challenges, and cache headers before attributing the issue to a platform cache.
5. For a replaced image, use a versioned asset URL where needed and keep the page canonical stable. Submit only authorized public URLs to platform inspectors. Existing messages can retain old previews.

Return the reviewed images or links, observed evidence, remaining unknowns, and any changed files. Distinguish local checks, public delivery, and an actual app preview. Stop before publication when visual approval is pending.
