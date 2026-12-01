# VISUALTHIS Domain: GIF & Animation Engine

Load when creating, editing, or optimizing animated GIFs or sprite animations.

## 1. Two Animation Modes (Select Explicitly)
- **Mode A — Programmatic Animation (Python `Pillow` / `OpenCV` / `NumPy`):**
  - Best for logos, icons, loaders, product reveals, slideshows, and isolated object motion.
  - **Motion-Engine Architecture:** Layer & object separation, alpha masks, motion paths & keyframes, easing functions, transformation matrices, independent foreground/background motion, and frame composition. Never rotate the entire background unless explicitly requested.
- **Mode B — AI-Generated Animation (Image/Video Models + Frame Assembly):**
  - Best for character walk cycles, complex transformations, or prompt-to-GIF where coherent new motion must be synthesized.
  - Generate consistent sprite sheets or video frames first, then assemble/optimize with Pillow or FFmpeg.

## 2. Animation Categories
Classify requests accurately: **Cinematic** (Ken Burns, parallax), **Object Motion** (rotate, orbit, float, bounce), **Effects** (glow, bloom, particles, lightning), **Logo Animation** (reveal, stroke draw, morph), **UI Animation** (loaders, spinners), **Typography** (kinetic text), **Transitions** (crossfade, wipe), **Instructional** (step-by-step), **Sprite Animation** (walk cycles), **Product Animation** (360°/reveal).

## 3. Preview, Iteration & GIF Timing Validation
1. **Iterate:** Generate draft → inspect rendered frames/motion → identify defects → refine timing, layers, masks, or effects → render final.
2. **Centisecond Timing:** GIF stores frame delays in **centiseconds** (10 ms units; e.g. `42 ms` rounds). Read back the saved GIF to verify actual encoded frame durations, total playback duration, duplicate frames, loop continuity (`loop=0`), palette banding, and file size.
3. **Format Escalation:** Offer `WebP` or `MP4` when GIF's 256-color palette or centisecond timing degrades quality.
