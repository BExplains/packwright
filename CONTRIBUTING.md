# Contributing with Packwright

For a workflow question or design discussion, start with [Packwright](README.md).
For code changes, describe the problem, your current workflow, and where the
source is checked out. Both maintainers and first-time contributors follow
the [project principles](PROJECT_PRINCIPLES.md).

## Connect a source checkout

Keep Packwright in its own folder. Shared RefPacks owns storage and grouping.
The H3 companion owns H3 preparation, prompt compilation and conditioning.

The two source directories are `ComfyUI-RefPacks` and
`ComfyUI-MiniMax-H3-RefPacks`. Clone or download both into the same parent directory
with those exact directory names to run the current full test suites.
The shared runtime does not require H3. The current test harness uses both.

Use your own fork or working copy. Have your assistant inspect the current branch
and working tree before editing. Explicitly authorize any branch action you want
it to perform. It must not switch or create branches automatically.

Use Python 3.10 or newer with torch and safetensors available. A virtual
environment is recommended. CPU tests use recording ComfyUI interfaces and do not
require pretrained weights or a running ComfyUI. Node.js is needed for the
frontend regression scripts, which use built-in modules.

## Verify the change

Run these commands from the directory containing both source checkouts.

```sh
python -m unittest discover -s ComfyUI-RefPacks/tests -v
python -m unittest discover -s ComfyUI-MiniMax-H3-RefPacks/tests -v
node ComfyUI-RefPacks/tests/test_merge_bundles_frontend.cjs
node --test ComfyUI-RefPacks/tests/test_defaults.mjs ComfyUI-RefPacks/tests/test_viewer_parser.mjs ComfyUI-RefPacks/tests/test_prepare.mjs ComfyUI-RefPacks/tests/test_viewer_frontend.cjs
node ComfyUI-MiniMax-H3-RefPacks/tests/test_image_inputs_frontend.cjs
```

Run affected checks. Changes to shared contracts generally require both suites.
Optional native-source comparisons use the environment variables documented in
VALIDATION.md. Report missing dependencies and skipped comparisons.
Frontend scripts do not establish live browser behavior, and CPU tests do not
establish model quality. Report live ComfyUI or GPU verification separately.

For runtime bugs, provide package and ComfyUI versions, model/VAE filenames,
workflow JSON, relevant prompt and toggles, reference map and full traceback.
Remove private data before sharing.

## Prepare a pull request

- Explain the concrete problem, resulting behavior and package ownership.
- Keep the diff focused. Add meaningful regression coverage for behavior changes.
- Update relevant technical docs and workflow examples.
- Describe compatibility effects, migrations if any, and verification performed.
- For dependent PRs, list prerequisites, companion changes and merge order.
  Separate runtime dependencies from test or example-workflow dependencies.
- Include material limitations and unverified model behavior.

An assistant may prepare code and a PR description locally. Explicitly authorize
pushing and opening the PR when you want it to publish the contribution.
Do not change release versions or run publication tooling unless requested.
Maintainers review and decide whether to accept, release or publish changes.

## Improve Packwright

Include a sample request, what Packwright did, and what a better response
would accomplish. Use the [role](Roles/Packwright/packwright.md) for agent
behavior and [knowledge](Roles/Packwright/packwright-knowledge.md) for
reusable techniques. Keep proposed project policy changes separate for review.
Use anonymized examples and check that relative links work in a fresh download.
