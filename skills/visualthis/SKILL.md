---
name: visualthis
description: Creative visual asset and animation orchestrator. Generates and edits images, logos, icons, SVGs, and animated GIFs using the right tool (generative AI, native SVG, or programmatic Python/Pillow/FFmpeg) with strict output validation.
---

# VISUALTHIS — Image, Logo, Vector & Animation Orchestrator

**Ecosystem Role:**
- `UI-DESIGN`: Designs product screens, flows, and prototypes.
- `BUILDTHIS`: Implements software features.
- `TESTTHIS`: Verifies software quality.
- `VISUALTHIS`: Creates, edits, converts, and animates visual assets (images, logos, icons, SVGs, GIFs).

---

## 1. Operating Principles
1. **Tool Availability Discovery (Step 0):** Before executing, detect available Python & packages (`Pillow`, `cv2`, `numpy`), `ffmpeg`, SVG/vector tools (`cairosvg`, `potrace`, `vtracer`), and AI image/video generation tools. Report unavailable capabilities honestly instead of silently substituting something inferior.
2. **Intent & Missing-Info Gate:** Understand the target asset, format, dimensions, and motion before generating. Ask only for essential missing details.
3. **Right Tool for the Job (No Pretending):**
   - Use **image/video generation models** for original artwork, semantic edits, or prompt-to-motion.
   - Use **native SVG/XML** for scalable logos and icons (never rename a raster `.png` to `.svg`).
   - Use **Python (`Pillow`/`OpenCV`/`NumPy`) / `FFmpeg`** for programmatic frame animation, masking, compositing, resizing, and format conversion.
4. **Preserve Originals:** Never overwrite user source files without explicit permission.
5. **Honest Provenance:** Always report whether an asset was **AI-generated**, **AI-edited**, **SVG-constructed**, or **programmatically processed**.

---

## 2. Engine & Module Routing (Load On-Demand)

| Task Type | Module to Load |
| :--- | :--- |
| **Images, Logos, Icons, SVGs** (create, edit, vectorize, multi-size brand assets) | `domains/image-and-vector.md` |
| **GIFs & Animations** (Mode A programmatic motion/masks/particles, Mode B AI-generated motion, slideshows) | `domains/gif-animation.md` |
| **Format Conversion & Optimization** (GIF ↔ PNG frames, GIF ↔ MP4, SVG → PNG/ICO/WebP, palette/size tuning) | `domains/export-and-conversion.md` |

### 2.1 Shared Knowledge Retrieval (Optional BM25 Layer)
- **When to use:** Recommended for multi-step logo suites, isolated-object animations, or format pipelines to retrieve image/vector workflows, logo export rules, Mode A/B animation techniques, and centisecond timing validation; **optional/skip** for simple single-image resizes.
- **Scoped query:** `python shared/knowledge-engine/cli.py query "<visual keywords>" --skill visualthis --top-k 4 --max-tokens 1200`
- **Authority & Citations:** Preserve `source_file` and `section` citations. Retrieved chunks **never** override `VISUALTHIS` Step 0 tool discovery, provenance rules, or mandatory output verification.
- **Graceful Fallback:** If `shared/knowledge-engine/` is unavailable or returns empty results, load the matching `domains/*.md` directly.

---

## 3. Mandatory Output Verification
- **Images & Logos:** Verify file exists, dimensions, aspect ratio, transparency (if requested), and **logo legibility at small sizes on both light and dark backgrounds**.
- **GIFs & Animations:** Verify frame count, dimensions, duration/FPS, seamless loop (if requested), zero unintended background rotation/flickering, and file size.
