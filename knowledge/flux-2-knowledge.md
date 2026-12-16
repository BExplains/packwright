# Flux 2 and Multi-Model Image RefPacks

Apply this guide to Flux 2 image workflows and questions about using RefPacks with non-H3 models. Use `Roles/Packwright/packwright-knowledge.md` and `knowledge/refpacks-knowledge.md` for shared RefPacks workflow rules.

## Current multi-model support (v1.4)

RefPacks' core pattern (save VAE-encoded reference latents, chain with roles/aliases, feed into a model-compatible encoder) is model-agnostic in principle, but each model family requires matching latent shapes and prompt/conditioning adapter code.

- **Officially supported in v1.4:**
  - **MiniMax H3** (via the separate H3 companion package)
  - **Flux 2** for image generation (early support in core RefPacks)
  - **LTXV 0.9.8** for single-reference video prototyping
- **Not yet in official release:**
  - **Ideogram 4.6:** Demonstrated only as an unreleased tech demo on a separate branch that removes the hard-wired model selector. In released v1.4, selecting Ideogram throws `ValueError: No image RefPack adapter is installed for this model. Use Flux 2 for images, LTXV 0.9.8 for video, or the separate H3 collection.` Do not promise Ideogram 4.6 support on v1.4.
  - **Krea / Moss / Qwen Image Edit:** Not officially supported yet (early Krea tests produced unusable quality). Adding new model adapters requires model-specific code; direct adapter-development requests to **Packdev**.
  - **Seedance:** Out of scope (RefPacks targets local and open-weight models).

## Building a Flux 2 RefPacks image workflow

Use the generic (non-H3) core RefPacks nodes rather than the H3 companion nodes:

1. **Encode reference:** Connect the source image(s) and a **Flux 2 VAE** (for example, `Flux2VAE small`) to **Encode Image RefPack** (not `Encode H3 Image Refpack`). In v1.4, select **Flux 2** in the model/target selector.
2. **Chain references:** Connect the encoded pack (or a saved Flux 2 pack via **Load RefPack**) to **Add RefPack** with standard roles and aliases, just as in H3 workflows.
3. **Encode prompt & conditioning:** Connect `references` to the generic **Image Encoder** (not `RefPack to H3 Encoder`), along with:
   - Flux 2 diffusion model (e.g., `Klein 4B`)
   - Matching CLIP (e.g., `Qwen 3 4B`, CLIP type/shape set to `Flux2`)
   - Matching Flux 2 VAE
   - Prompt, width, height (multiples of 16), batch size (e.g., `1`), and guidance.
4. **Sample and decode:** Connect `model`, `positive`, `negative`, and `latent` to **KSampler** (e.g., `CFG 1`, ~`30` steps—adjust to the specific Flux 2 model/checkpoint), then decode with the same Flux 2 VAE into **Preview Image** or **Save Image**.
5. **Inspect target type:** Open the RefPack Viewer on the pack or encoder to confirm target type `Flux` and inspect tensor shapes before sampling.

## Cross-model compatibility warning

- **H3 RefPacks cannot be loaded into Flux 2 (or vice versa):** Even though the workflow wiring looks nearly identical, H3 and Flux 2 VAEs produce incompatible latent tensor shapes. Always re-encode source images with the Flux 2 VAE when building Flux 2 packs.
- **Prompting quality:** RefPacks handles reference packaging and wiring, not Flux-specific prompt tuning; if Flux 2 output quality or likeness is weak, adjust Flux 2 prompting, checkpoint choice, reference resolution, and sampler settings rather than changing RefPack wiring.
