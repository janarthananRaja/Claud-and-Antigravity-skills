# Engine 4: Visual Prototyping

Load when producing visual previews or interactive prototypes.

## Objectives
1. **Visual First:** Present actual rendered screens/prototypes before lengthy explanations.
2. **Real Interactions:** Buttons, forms, filters, drawers, and state transitions must actually work—no dead placeholders.
3. **Realistic Domain Content:** Use authentic, domain-specific copy, SKUs, metrics, and edge cases (zero-stock, long names, errors).
4. **Self-Contained & Responsive:** Prototypes must adapt cleanly across desktop, tablet, and mobile viewports.
5. **3D & Image-to-3D Prototypes:** Distinguish **procedural Three.js primitives** (fast concept preview) from **real `.glb`/`.gltf` meshes**. Always include studio environment lighting (`RoomEnvironment` + `PMREMGenerator`) so metallic PBR materials render accurately. When a user uploads a 2D image for 3D, design the async **Image-to-3D flow** (Upload → Backend provider e.g. Meshy/Tripo → `.glb` → `GLTFLoader`) and clarify **visualization vs. measurement/CAD accuracy** plus multi-angle upload support.
