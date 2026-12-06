# FWUI Brand Folder (v5: Bahnschrift wordmark, Charcoal & Crimson)

| File | Use |
|---|---|
| `brand-guide.pdf` | 4-page guide covering the logo suite, colors, type, and usage rules |
| `logos/svg/wordmark-primary.svg` | Main logo on white or light backgrounds |
| `logos/svg/wordmark-reversed.svg` | Main logo on Charcoal or dark photos |
| `logos/svg/wordmark-horizontal.svg` / `-reversed` | Horizontal lockup: website header, email signature, small spaces |
| `logos/svg/wordmark-black.svg` / `wordmark-white.svg` | One-color versions |
| `logos/svg/badge-primary.svg` / `badge-light.svg` | Round badge: certificates, video bug, stickers, shirts |
| `logos/svg/icon.svg` | Avatars, favicon, app icon |
| `logos/png/` | Transparent PNGs of all of the above (wordmarks 2000 px wide, badges 1024 px, icon 512 px) |
| `source/build_logos.py` | Regenerates all SVGs: `python3 brand/source/build_logos.py brand/source/fonts/bahnschrift.ttf brand/logos/svg` (needs Python, fonttools, uharfbuzz, and Bahnschrift from C:\Windows\Fonts copied to `source/fonts/`, which is kept out of the repo) |

All lettering is converted to outlines, so the files render the same everywhere without fonts installed.

**Colors:** Charcoal #1E1F21 · Crimson #A51C30 · Silver #ECEBE8 · Steel Gray #87888B
**Type:** Bahnschrift Bold/SemiBold (wordmark, print headlines; Windows-supplied Microsoft font: OK for logos and print, not allowed as a hosted web font). Website headlines: Bahnschrift where installed, Barlow (free) elsewhere. Text: Inter.
