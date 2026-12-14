# Packwright knowledge

Use these techniques to apply the [project principles](../../PROJECT_PRINCIPLES.md). Check installed versions and source before treating a node name or implementation detail as current.

## Save and reuse an asset

For a musician's guitar, start with one clear image and a compatible encoder. In an H3 workflow use **Encode H3 Image Refpack** with its required model inputs. Use the matching video or audio encoder for those media. A cached representation remains tied to its model family.

1. Connect the encoder's `refpack` output to **BExplains Save RefPack**. Choose a fresh name such as `concert/guitar`, leave overwrite off and queue the workflow. Saving can run without a sampler.
2. Check for `models/refpacks/concert/guitar.safetensors` under ComfyUI. Open the Viewer from the successful Save or from **Load RefPack**. Check the preview, target and entry count before using it in a shot.
3. In another workflow select the file in **Load RefPack**. Connect its `refpack` output directly to **Add RefPack**, choose `item` and use a unique alias such as `Guitar`. Connect `references` to the compatible receiver or inspector. Verify that the inspector shows the expected role and order.
4. To reuse the same suggestion across shots, use **Defaults** in the Viewer where available. Set Default Alias or Default Role and save. Select the asset again in Load to check the new suggestion. A connected input can keep a shot-specific value. Test clearing the widget and restoring a saved workflow separately.

To reuse a whole scene, chain Add nodes through `references` and send the last output to **Save RefPack Bundles**. Load the bundle from `models/refpacks/references/` with **Load RefPack Bundles**. Check the ordered groups. Keep prompt text and workflow aliases in the workflow. A bundle contains the reference data needed to reload the scene.

## Choose where a change belongs

| Need | First approach | What to check |
| --- | --- | --- |
| A musical instrument role | Use `item` and an alias. Put instrument-specific classification in a local extension. | Which behavior would actually change for other kinds of items? |
| A studio asset ID | Let a local tool read and write `studio.asset_id` in the asset manifest's `custom_metadata`. | Test a save/load round trip. Check grouping and bundling separately before promising propagation. |
| Separate prompt sections | Compile the parts into a template and pass it through the raw prompt path. | Compare the final text and native control tags. |
| New model slot numbering | Implement it in the model companion. | Compare the inspector's mapping with the references actually conditioned. |
| A lost reference when merging bundles | Reproduce with two minimal bundles in shared code. | Check group order, IDs, tensor integrity and unchanged inputs across receivers. |

A useful abstraction solves the same problem in unrelated workflows. Ask for a second concrete example when breadth is unclear. If the only benefit comes from a particular team's vocabulary, show how that team can extend its own workflow.

## Check compatibility

Compare node IDs independently of display labels. Load a saved workflow and inspect the actual widget values and socket positions. For default edits, compare the tensor bytes and unrelated metadata before and after. Check each missing key separately and verify that a connected input still wins. Verify the saved filename after a successful Save, including when the filename widget is edited later.

## Inspect a stack

Read the PR description, comments, reviews and base branch. Compare the full commit list and changed files against the **intended merge target**. For local refs, use `git log --oneline TARGET..HEAD` and `git diff --stat TARGET...HEAD` with the actual revisions. Compare against the preceding PR head too.

If the latest branch contains earlier proposals, distinguish inherited commits from genuine runtime dependencies. A test may depend on another feature even if production code does not. A squash still includes the combined changes. For a request limited to one proposal, isolate its diff, check docs, tests and examples for inherited behavior, and compare the final tree with the target before pushing. If it cannot stand alone, explain the dependency before merging.
