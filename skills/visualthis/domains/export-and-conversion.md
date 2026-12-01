# VISUALTHIS Domain: Export, Conversion & Optimization

Load when converting between visual formats or optimizing asset size/quality.

## Supported Conversions
- **GIF → PNG Frames / Static Frame** (extract all or key frames)
- **GIF ↔ MP4 / WebM** (via `FFmpeg` when installed)
- **SVG → PNG / WebP / ICO / PDF** (preserve crispness at target DPI/sizes)
- **PNG → SVG** (vectorization via `potrace`/`vtracer` when available; disclose quality limits)
- **Image Sequence ↔ Sprite Sheet**

## Optimization Rules
- Control GIF color palette (`256` colors max, dithering only when it reduces banding without noise) and frame count/dimensions to balance smoothness vs. file size.
- Verify every exported file exists, opens cleanly, and matches requested dimensions.
