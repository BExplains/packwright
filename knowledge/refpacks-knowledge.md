# Core RefPacks

Apply this guide to all RefPacks workflows across supported model families. Use it alongside `Roles/Packwright/packwright-knowledge.md` (which covers basic save/load/viewer steps and canvas-editing rules) and the relevant `<model>-knowledge.md` guide.

## What RefPacks does (and does not do)

RefPacks is a modular reference-management and prompt-compilation layer for ComfyUI. It pre-encodes visual, motion, and audio references into reusable `.safetensors` files, organizes them into chains or bundles, validates reference tags before sampling, and translates concise creative prompts into model-specific prompt templates.

- **Does not change model behavior:** RefPacks finishes before sampling begins. It does not train a model, modify KSampler math, improve a VAE, or inherently raise output quality or raw sampling speed. Given identical models, VAEs, resolutions, seeds, and prompts, RefPacks produces equivalent results to direct references.
- **Not a LoRA:** `.safetensors` is only a tensor container format, not a LoRA. RefPacks stores pre-encoded reference latents (plus metadata and cached previews) and requires no training or manual `.txt` image captioning. Use descriptive filenames such as `Mai.character` or `RedPantsuit.outfit` so contents are clear at a glance.
- **LoRAs vs. references:** LoRAs are model adapters placed between diffusion model loading and the encoder/sampler; they shift how a model interprets styles or broad concepts. References provide concrete visual or motion ground truth (a specific face, tattoo, garment, or move).
- **Direct references vs. RefPacks:** Direct/one-off references can be slightly faster on a single run because there is no file write, but they force re-encoding on every repeat run (especially costly for video motion clips) and require manual prompt renumbering whenever images are added or removed. RefPacks supports **ad-hoc encoding** (encode inline without saving) and an **autosave pattern** (place **Save RefPack** between Encode and Add, then swap to **Load RefPack** once you want reuse).

## Installation, packages, and updates

RefPacks uses a two-package architecture:

1. **Core RefPacks package** — model-agnostic nodes (Add, Load, Save, Bundles, Merge, Viewer, generic encoders).
2. **Model-specific companion package** (for example, the MiniMax H3 companion) — model-specific encoders and receivers.

Install **both** packages via ComfyUI Desktop Extensions, ComfyUI Manager (e.g., on RunPod), or manual `git clone` from GitHub. Demo workflows (`01` for using packs, `02` for creating packs) are included in each package's `workflows` directory under `custom_nodes`.

These are well-known Comfy Registry packages. Use the IDs for `install_node`; the display names are for searching in Manager:

| Package | Registry ID | Display name | Source repository |
| --- | --- | --- | --- |
| Core RefPacks | `bexplains-refpacks` | BExplains RefPacks | `BExplains/ComfyUI-RefPacks` |
| MiniMax H3 companion | `bexplains-h3-refpacks` | MiniMax H3 RefPacks (BExplains) | `BExplains/ComfyUI-MiniMax-H3-RefPacks` |

Install core before H3. Registry search can be sensitive to wording and word order: if a narrow title search such as “BExplains H3 RefPacks” returns nothing, search `bexplains` to list available packs, then match the intended package by its display name and Registry ID. `H3 RefPacks` is another useful search. A broad search can include other BExplains packs; install only what the user requested. Verify current availability and version in the live Registry rather than treating this list as a release-status guarantee.

- **Refresh file lists:** Newly saved packs do not appear in **Load RefPack** dropdowns automatically; press `R` in ComfyUI to refresh.
- **After installing or updating:** Perform a **full ComfyUI restart** (not just a browser reload). If new features (such as aliases in v1.3 or the Viewer in v1.4) do not appear, the registry cache may be stale or awaiting review—select the explicit version number in Manager, uninstall and reinstall, or update directly from GitHub.
- **Open source & scope:** RefPacks is MIT-licensed and built/tested for ComfyUI only (not WanGP, Tela, or other frontends).

## Encoding resolution and mixed aspect ratios

RefPacks defaults to high fidelity and exposes one main quality/speed control: **`reference_megapixels`**.

- **Default (`0.3 MP`):** Balanced baseline for character sheets and general references.
- **Higher fidelity (`0.8–1.5 MP`):** Useful for hero face close-ups or fine details, at the cost of larger packs and higher VRAM/sampling time. VRAM scales quadratically with image dimensions (doubling width and height increases VRAM roughly 4×).
- **Lower fidelity (`0.04 MP`):** Effective for silhouette/mannequin motion clips (for example, a 73-frame dance clip at `0.04 MP` is ~1 MB and preserves motion cleanly when subject/background contrast is high). Use higher resolution if tracking motion in a busy/cluttered scene.
- **File size expectation:** Latent encoding is not compression. Saved RefPacks can be larger on disk than compressed source images at the same pixel count.
- **Mixed aspect ratios (v1.2+):** Do not force mixed-aspect-ratio images through a single **Batch Images** node, which crops all inputs to match one aspect ratio (cutting off heads/feet) and can smooth fine texture detail. Connect images to the individual image inputs on **Encode Image RefPack** instead—each socket accepts either a single image or a batch.

## Roles, aliases, and dynamic references

- **Roles (`Add RefPack`):** Assign a semantic role (`subject`, `character`, `outfit`, `location`, `motion`, `audio`, `style`, `item`, or generic `reference`).
  - Use **`character`** for people/characters; use **`subject`** when you want fuller retention across the subject (including accessories/details) or for non-human subjects.
  - Use **`reference`** (generic) for static poses (`<Reference 1>` or `<Picture 1>`) or targeted visual details (`<Mai> has a tattoo as shown in <Reference 1>`).
  - Use **`style`** for visual style, lighting, or color palette references.
- **Named aliases (v1.3+):** Set an alias (spaces are supported, such as `Latina Woman`) on **Add RefPack** so prompts stay readable and immune to chain-order shifts. Do not reserve native numbered tags like `Subject 1` as custom aliases.
- **Dynamic references (`Use only referenced`):** Enabled by default in v1.3+. You can wire an entire cast, wardrobe, and motion library into a chain, and the encoder includes only the packs referenced in the prompt—cutting inference overhead and preventing reference bleed from unused packs.
- **Strict tag validation:** Every `<Alias>` or `<Entity N>` token in a compiled prompt must match a pack present in the chain, or the encoder raises `ValueError: Prompt refers to missing <TOKEN>`. This catches unwired packs and typos before sampling.
  - For an extra/random character not backed by a RefPack, do not wrap them in angle brackets (describe them in plain text or switch to raw prompting).
- **Multi-item packs:** When one pack contains several variations (for example, multiple outfits or poses), combine descriptive text with the pack tag (`<Mai> wearing the red pantsuit in <Outfit Pack>`) or reference individual indexed entries (`<Picture 1>`, `<Picture 2>`) verified via the inspector.

## Bundles and reusable subgraphs

Keep individual assets modular—do not bake visuals, outfits, and audio into a single RefPack, because every loaded tensor inside a pack adds sampling cost even when unused.

- **Bundles:** Group related packs by sending a chained `references` output to **Save RefPack Bundles** and reloading with **Load RefPack Bundles** (`models/refpacks/references/`).
- **Combining multiple bundles or chains:** Use **Merge RefPack Bundles**, which merges any combination of bundles and individual reference chains.
- **Adding a RefPack to an existing bundle:** Load the existing bundle → chain the new RefPack(s) → merge them with **Merge RefPack Bundles** → save as a new bundle (enable **Overwrite** to replace the original).
- **Known bundle limitation:** Character aliases are not currently preserved inside saved bundles, and bundled characters appear as `<subject n>` rather than `<character n>`. Keep workflow-level aliases outside bundles when alias addressing is required.
- **Project-wide ComfyUI Subgraphs:** For multi-scene projects, group your character/location/outfit chain into a ComfyUI Subgraph and save it to your library. Expose each **Load RefPack** node's `Enabled` toggle and add a `References` input/output merged inside so you can toggle defaults or inject shot-specific overrides. Note that updating a subgraph in ComfyUI's library does not retroactively modify instances already placed on existing canvases.

## RefPack Viewer and inspection (v1.4+)

The Viewer behaves differently depending on where you open it:

1. **Single pack (**Load RefPack** viewer icon):** Shows cached low-resolution previews, target model, tensor shapes, entry count, file size, metadata, and diagnostics—no VAE required.
2. **Reference chain (**Add RefPack** viewer icon):** Shows all packs in the chain up to that node, including playable cached motion frames—no VAE required.
3. **Full decoded inspection (**BExplains Inspect Refpacks**):** Connect the matching VAE (and Audio VAE if inspecting audio) and queue the node to decode full-fidelity images, video, and audio, plus inspect the reference map and compiled prompt. If inspecting a chain without a prompt, disable **Use only referenced** so all packs in the chain appear.

You can also open the standalone Viewer from the ComfyUI top-left menu or top bar icon and drag-and-drop individual RefPacks or Bundles directly into it.

## Asset preparation best practices

- **Characters:** There is no single "universal character sheet." Match detail to shot framing: use high-resolution face/expression packs for close-ups and dialogue, and lean body/turnaround sheets for medium or wide shots. Separate purpose-built packs (e.g., body sheet + expression closeup pack) beat one giant merged sheet because you only load what each shot needs.
- **Outfits:** Isolate the garment cleanly without another person's face, hair, or body (leaving a character's hair or body causes bleed onto the new subject). Crop cleanly rather than painting a solid white circle over a head (models may render a white circle). Be cautious with 4-channel RGBA transparency, as not all models interpret `alpha = 0` cleanly. With dynamic references, one outfit per pack with a descriptive alias (`<Red Pantsuit>`) is cleaner and faster than bundling many outfits together.
- **Styles:** Prompt the exact stylistic attribute you want (`In the style of <Style 1>`, `Using the color palette of <Style 1>`, `Using the lighting in the style of <Style 1>`). For strict style lock (such as pure anime from live-action footage), combine the Style RefPack with a styled first-frame guide.
- **Locations:** "Think like a camera, not an architect." Packing four flat room-wall photos into one RefPack does not teach the model 3D spatial relationships (corners, opposite angles, occluded areas), causing hallucinations when the camera moves. Pre-visualize/dry-film the location (e.g., studio flight shots or 360 pans), extract consistent generated frames, and combine with camera/frame guides.
- **Fine details and accurate props:** Use a dedicated closeup pack with the `reference` role, use the `subject` role for fuller retention, or build complex/historically accurate props in 3D first and render exact reference angles and motions.
- **Randomizing packs:** Use general ComfyUI randomizer nodes (such as `Random-Node` or `KJNodes` batch randomizers) rather than expecting built-in randomization in RefPacks.

## Cross-model portability and boundaries

- **No direct cross-model loading:** A RefPack encoded for one model family (such as MiniMax H3) cannot be loaded directly into another model family (such as Flux 2) because their VAE latent shapes differ.
- **Future-proof re-encoding:** Because RefPacks preserve high-fidelity encoded assets (images, frames, waveforms) rather than lossy compressed summaries, packs can be decoded/extracted and re-encoded with a new model's VAE when migrating to future models.
- **Current ecosystem boundaries:** RefPacks focuses on local and open-weight models in ComfyUI (proprietary cloud-only models such as Seedance are out of scope). Check the matching `<model>-knowledge.md` guide for model-specific adapter support.
