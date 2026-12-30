# Inbound vs Outbound post variations

Six 1080x1350 single posts, saved in `variations/`.

| File | Theme | Layout |
|---|---|---|
| `v1_dark_intent-spectrum.jpg` | Dark | Buyer intent bar with inbound cards and outbound tiles |
| `v2_soft_bento.jpg` | Soft | Bento board |
| `v3_dark_pull-vs-push.jpg` | Dark | Pull vs. push panels |
| `v4_soft_logo-wall.jpg` | Soft | Logo wall |
| `v5_dark_gtm-table.jpg` | Dark | Numbered table of channels and tools |
| `v6_soft_editorial.jpg` | Soft | Editorial headline with logo pills |

## Rerun it

You need Python 3 with Pillow, and Node with Playwright and its Chromium:

```bash
pip install pillow
npm install -g playwright
npx playwright install chromium
```

Then, from the repo root:

```bash
python3 posts/inbound-vs-outbound/tools/render.py          # all six
python3 posts/inbound-vs-outbound/tools/render.py v2 v5    # only some
python3 posts/inbound-vs-outbound/tools/render.py --out /tmp/preview
```

By default this overwrites the images in `variations/`. If any content runs into the footer, it names the variation and writes nothing.

## Change it

Everything is in `tools/`:

- `post6.py` holds the text and layouts. `NAME` and `INIT` set the branding, `INB` and `OUT` list the channels and tools, and `v1()` to `v6()` are the layouts.
- `assets/` holds the logos and fonts. To replace a logo, save the new file under the same name.
- `render.py` runs the whole job, and `shot.js` takes the screenshots for it.

The PNG logos were cut out of a reference image, so swap in high-resolution originals if you have them.
