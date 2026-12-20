# Advanced 3D Game & Graphics profile

Research-derived, runtime-neutral selection guide; not an installer or a verified host inventory. Candidates below require upstream identity, license, release and platform checks before promotion. Existing catalog entries are reused rather than duplicated.

## Candidate tools

| ID | Category | Upstream | Method | Package / selection |
|---|---|---|---|---|
| typescript | engineering | https://github.com/microsoft/TypeScript | npm | typescript |
| vite | engineering | https://github.com/vitejs/vite | npm | vite |
| playwright | engineering | https://github.com/microsoft/playwright | npm | @playwright/test |
| vitest | engineering | https://github.com/vitest-dev/vitest | npm | vitest |
| meshoptimizer | art | https://github.com/zeux/meshoptimizer | npm | meshoptimizer |
| ktx-software | art | https://github.com/KhronosGroup/KTX-Software | release | KTX tools |
| basis-universal | art | https://github.com/BinomialLLC/basis_universal | release | basisu |
| open3d | art | https://github.com/isl-org/Open3D | pip | open3d |
| gdal | art | https://github.com/OSGeo/gdal | platform-package | GDAL CLI |
| qgis | art | https://github.com/qgis/QGIS | platform-package | QGIS |
| embree | art | https://github.com/RenderKit/embree | release | Embree SDK |
| spector-js | game | https://github.com/BabylonJS/Spector.js | npm | spectorjs |
| opencv | art | https://github.com/opencv/opencv | pip | opencv-python-headless |
| pillow | art | https://github.com/python-pillow/Pillow | pip | Pillow |
| cgal | art | https://github.com/CGAL/cgal | platform-package | CGAL SDK |

## Capability selection

- Desktop editors: use the [Unreal, Unity and Blender guide](editor-mcp.md) for optional live MCP access and engine-specific asset imports. The browser profile remains independent.
- Browser runtime: existing three + rapier; project-local TypeScript, Vite. WebGL2 baseline; WebGPU/WGSL only after adapter and feature probe. GLSL/WGSL are languages, not installable tools. Native Web Audio and Gamepad APIs need capability tests.
- Assets: existing Blender (headless Python, Geometry Nodes, Cycles), gltf-transform, gltf-validator, FFmpeg, Krita and material-maker. Add meshoptimizer and KTX tools when measured benefit justifies them; Basis Universal is an alternative encoder path, not mandatory alongside KTX. gltf-validator is a JS library; use a small Node wrapper, not an assumed CLI.
- Geometry: Open3D or CGAL only for concrete mesh processing needs; inspect CGAL component licensing. Embree is optional for custom CPU ray tracing; prefer existing Cycles for ordinary baking.
- Geography: GDAL CLI for coordinate conversion and preprocessing; QGIS desktop only when interactive editing is needed. OpenStreetMap is a data source, not a package; record attribution, ODbL obligations, data date and CRS. No live tile dependency.
- Verification: Playwright + Vitest, browser performance APIs, Spector.js for WebGL captures. GPU timer queries require extension support and disjoint checks; browser memory estimates are not measured VRAM. WebGPU profiling needs separate supported instrumentation.
- Image processing: reuse existing Pillow/NumPy where present; OpenCV headless only for needed image analysis.
- Houdini, Substance, hosted image/3D/audio generation: deferred, license/credential/cost approval required; no mandatory external provider. Codex is an optional client; model entitlement and execution budget are outside CraftKit.

## Research-to-capability map

| Production concern | Tool capability and smoke test |
|---|---|
| Road geometry and spatial design | GDAL/Blender: import projected sample, export connected road mesh, validate units and topology |
| Vehicle dynamics | Rapier: replay fixed input at different render rates, compare pose and collision |
| Large world geometry | meshoptimizer/Three.js: compare LOD error, draw calls and frame time on same camera path |
| Streaming and residency | browser instrumentation: cross boundaries and reverse direction, log readiness and resource disposal |
| Lighting and reflection | Blender/Cycles or optional Embree: bake sample; compare dynamic material response and reflection under controlled lighting |
| Texture delivery | KTX2 encode/decode sample, inspect supported GPU transcode target and fallback |
| Dynamic world state | Vitest/Playwright: mutate road graph, assert render/collision/navigation/save consistency |
| AI and traffic | deterministic replay with blocked route and alternative path; capture state and outcome |
| Visual/audio review | Playwright screenshots/video, FFmpeg, Web Audio: inspect real frame sequence and state-linked audio |
| Content and progression | graph reachability and real input replay; configuration alone does not establish playable content |

## Environment gates

1. Inventory OS/arch, disk, RAM, GPU/driver, browser adapter, Node/Python/Blender versions and existing packages. Separate headless software-rendering smoke tests from GPU performance claims.
2. Resolve exact upstream release, package, license and integrity; pin project dependencies and lockfiles. Install only approved missing items, isolated by project. No automatic global installs.
3. Run a real browser render, Blender export/import, asset validator, physics replay, test runner and offline static build. Record commands, versions, raw output and PASS/FAIL/BLOCKED.
4. Profile a fixed route, resolution, graphics preset and seed with warm-up and repeated runs. Report average FPS, P95/P99 frame time, load latency and resource proxies with units; compare same workload before/after. Do not claim 60 FPS without hardware evidence.
5. Keep local STACK.md and rollback record; distinguish registered skills, installed binaries and tested capabilities. No credentials in Git.

## Boundaries

RGD/RLD, art direction, narrative design and production orchestration belong in LordsHarness; general acceptance contracts belong in Craftbase. This profile supplies tool selection and smoke-test evidence only. Benchmark-specific prompts, hidden tests and scoring answers are excluded. The candidate list above is separate from the [selected skills](../skills/inventory.md) and makes no host installation claims.
