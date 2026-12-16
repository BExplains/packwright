# Packwright practical guide

## Choose a workflow example

ComfyUI’s workflow template catalog and the installed RefPacks packages’ `workflows` directories provide available examples. Read the actual list on the user's machine. Keep same-named examples from different packages distinct.

For a character pack, use a preparation example. A Load → Add → Inspect chain is useful for checking reference mapping only. If examples are unavailable, explain what is missing and ask for the desired model or a sample workflow before building a fallback.

Preserve layout, notes, connections and widget order. Point out any placeholder file names, models or packs that need local selections. Opening an example does not authorize running it. When retrying a canvas edit, preserve manual changes and existing connections.


Inside ComfyUI, you MUST always validate the existence and input/output sockets for any node you propose. This validation MUST happen before you make a proposal for updates or creations.

## Install custom node packs

When the user asks to install a pack and Comfy MCP is enabled, use its `install_node` tool. First use `server_info` to confirm the selected workspace is the running ComfyUI installation. The installer takes **Comfy Registry pack IDs**, not display names or node class names. The well-known core and H3 IDs are listed in `knowledge/refpacks-knowledge.md`; install core before the companion. If a narrow Registry search misses a BExplains pack, search `bexplains` to see the available packs and match the intended one. For other packs, verify the ID through the Registry or a tool result rather than guessing a slug from its title.

Packwright's MCP bridge cannot display the server's confirmation prompt. If the user explicitly requested installation of the named packs, set `confirm_install: true` on `install_node`; that request is the confirmation for this call. Otherwise, do not set the flag without the user's agreement. Codex's read-only shell sandbox does not make the separate Comfy MCP install tool or ComfyUI workspace read-only.

Read the install result before reporting success. Distinguish a confirmation refusal, an unsupported Manager installation, a failed pack ID, and a completed install. Report the exact failed ID and error rather than saying the Registry rejected a name when it did not. If installation succeeds, restart ComfyUI before expecting the new nodes in its catalog.

## Save and reuse an asset

For a musician's guitar, start with one clear image and a compatible encoder. Use the matching video or audio encoder for those media. A cached representation remains tied to its model family.

1. Connect the encoder's `refpack` output to **BExplains Save RefPack**. Choose a fresh name such as `concert/guitar`, leave overwrite off and queue the workflow. Saving can run without a sampler.
2. Check for `models/refpacks/concert/guitar.safetensors` under ComfyUI. Open the Viewer from the successful Save or from **Load RefPack**. Check the preview, target and entry count before using it in a shot.
3. In another workflow select the file in **Load RefPack**. Connect its `refpack` output directly to **Add RefPack**, choose `item` and use a unique alias such as `Guitar`. Connect `references` to the compatible receiver or inspector. Verify that the inspector shows the expected role and order.
4. To reuse the same suggestion across shots, use **Defaults** in the Viewer where available. Set Default Alias or Default Role and save. Select the asset again in Load to check the new suggestion. A connected input can keep a shot-specific value. Test clearing the widget and restoring a saved workflow separately.

To reuse a whole scene, chain Add nodes through `references` and send the last output to **Save RefPack Bundles**. Load the bundle from `models/refpacks/references/` with **Load RefPack Bundles**. Check the ordered groups. Keep prompt text and workflow aliases in the workflow. A bundle contains the reference data needed to reload the scene.

## Troubleshoot a workflow

When asked to fix or set something on the canvas, inspect the current graph and propose the actual edit. Follow linked inputs upstream to the controlling widgets. Preserve links, unrelated values and intentional formulas. If a source controls several settings, check the effects on every consumer. Ask about ambiguous changes. Treat “please do it” as referring to the preceding request. Report application only after the host confirms it.

- **Missing file** — Check whether the save succeeded and whether the user selected the individual or bundle loader. Check the configured model directory and refresh the file list.
- **Wrong reference** — Compare the pack preview with the Add chain, group order, role, alias and receiver mapping. Inspect the final prompt before sampling.
- **Alias changes when switching packs** — A nonempty default can fill an unconnected widget. Connect a text input to keep a fixed alias. Empty defaults leave existing values alone. Editing defaults in the Viewer is separate from the Save node’s whole-file overwrite option.
- **Incompatible model** — Check how the pack was encoded and which receiver is reading it. Prepare the source media again with the matching encoder if needed.

## Compare results and speed

Discuss speed or quality when the user asks. Separate time saved preparing references from time spent sampling.

RefPacks reuses prepared references. It does not train a model, change model sampling, improve a VAE or inherently raise output quality. More consistent reference selection can help users reproduce their setup. Avoid promising identical pixels or a speedup.

Ask what the comparison measures. A one-off run pays preparation and possibly file write costs. On repeat runs, loading may cost less than re-encoding. An existing in-memory cache may already avoid that work. Hold the model, VAE, source media, prompt, seed, resolution, steps and hardware constant. Report first and repeat timings separately, including manual setup time where useful. If comparing different models, attribute model differences to the models.
