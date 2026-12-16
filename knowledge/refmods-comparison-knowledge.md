# RefPacks vs. RefMods (MiniMax H3)

Apply this guide when comparing RefPacks with MiniMax H3 RefMods, diagnosing quality/speed/timing differences between them, or migrating an existing RefMods workflow to RefPacks.

## Core technical comparison

Both RefPacks and RefMods pre-encode references with the **same H3 VAE** and store the resulting latents in `.safetensors` files. Neither changes how the H3 diffusion model samples. When configured to preserve identical resolution, frame count, and inputs, both produce equivalent encoding; differences come from their defaults, compression policies, and where they hook into the workflow.

| Dimension | RefPacks | RefMods |
|---|---|---|
| **Default tradeoff** | High fidelity by default; user dials down `reference_megapixels` when speed/size matters | Aggressive compression by default (`compressed_reference`, tiny files, fast sampling, heavy fidelity loss) |
| **Fidelity control** | One primary dial (`reference_megapixels`) | Many interacting settings (`compressed_reference` vs. `full_reference`, short-edge resolution, `latent_frames`, `refinement_steps`, `max_tokens`, latent pool width/height, presets) |
| **Prompt tag binding** | Runs *inside* the text encoder—`<Alias>`, `<Picture N>`, `<Motion 1>`, `<Outfit 1>` bind reliably | Standard **Apply H3 RefMod** runs *after* text encoding—tags are not bound; `<Subject 1>` works only when H3 guesses |
| **Ad-hoc references** | Inline via `Encode H3 ... Refpack` → `Add RefPack` | Experimental RefMod text encoder lacks lightweight ad-hoc inputs without configuring full **Create H3 RefMod** nodes |
| **Encoding speed** | Fast (seconds)—no heavy compression optimization pass | Slow (minutes per attempt when optimizing/compressing) |
| **Mixed aspect ratios** | Preserved via individual image sockets (v1.2+) | Default video-style encoding crops images to match the first image's aspect ratio (separate image RefMod node required) |
| **Model portability** | Core format is model-agnostic; high-fidelity latents can be decoded and re-encoded for future models | Hard-coded to MiniMax H3; compressed RefMods cannot recover original fidelity |

## Why RefPacks files are larger (and why motion differs)

Because both systems use the same VAE, smaller RefMod files strictly contain less data:

- **Default RefMod compression drops frames or resolution:** In **Create H3 RefMod**, `compressed_reference` degrades frames heavily, and default `latent_frames = 16` retains only ~5 frames across a 2-second 48-frame clip (~90% of frames dropped).
- **Temporal compaction even in `full_reference`:** Even when switching RefMod to `full_reference`, `manual`, `refinement_steps = 0`, `max_tokens = 0`, `2048` short edge, `64 × 64` pool, and `102` latent frames on a 68-frame clip, RefMod compacted the clip to **56 frames** (dropping 12 frames / ~0.5 seconds of fast animation). RefPacks preserves all 68 frames and pads to H3's next `5 + 17k` boundary (**73 frames**); trimming 5 padded frames is lossless, whereas missing frames cannot be reconstructed.
- **RefMod `concept_type` is metadata-only:** Aside from slight handling for `identity`, RefMod concept types (`pose_motion`, `style`, `background`, `ambience`, etc.) and presets like `motion_only` do not fix compressed motion loss.
- **Total workflow time vs. sampling time:** If a RefPack is encoded at higher fidelity than a RefMod, KSampler takes longer because it processes more tokens. Lowering RefPack `reference_megapixels` (e.g., `0.04 MP` for dance motion) matches or beats small footprints while avoiding repeated multi-minute RefMod re-encoding trials.

## Why prompt tags fail with `Apply H3 RefMod`

In the standard RefMods workflow, **Apply H3 RefMod** attaches references at the conditioning stage *after* the text encoder has already run. Because the text encoder never sees those references, tags such as `<Picture 2>`, `<Outfit 1>`, or `<Motion 1>` cannot bind to them—and filenames or descriptions are not triggers. This causes multi-character and multi-asset prompts to drift or ignore tags. RefPacks solves this by encoding and compiling references directly in the text encoder stage.

## Interoperability, migration, and project status

- **Format incompatibility:** RefPacks cannot be loaded in a RefMod loader, and RefMods cannot be loaded in a RefPack loader.
- **One-way conversion:** You can decode/extract a RefPack to create a RefMod, because RefPacks preserve original fidelity. You cannot convert a compressed RefMod back into a full-fidelity RefPack—recreate packs from source media instead.
- **Gradual migration:** You can run **Apply H3 RefMod** downstream in conditioning *after* **RefPack to H3 Encoder** while migrating assets one by one, keeping in mind that the RefMod portion remains unaddressable by prompt tags.
- **RefMods status (as of Dec 2026):** The original RefMods repository was abandoned by its author, though open-source forks exist. If an existing RefMods setup already works well for a user's needs, there is no obligation to replace it; recommend RefPacks where prompt addressability, high-fidelity motion, multi-character control, dynamic references, or cross-model reuse matter.
