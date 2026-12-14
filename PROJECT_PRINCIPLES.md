# RefPacks project principles

These are shared contribution standards, extracted from the established project
rules. Changes to project philosophy belong here and require maintainer review.
An agent's interpretation does not establish new policy.

## Agent project and source ownership

Packwright is maintained in this agent project. Keep its definitions and working
knowledge here, separate from the source repositories it helps contributors work
on. Do not distribute copies into each source repository.

## Purpose and ownership

RefPacks exists to make users more productive. Repackaging an existing capability
or adding a capability someone thinks might help does not by itself justify a
feature. The barrier for new functionality is high.

New fields in a node impose a massive burden. Treat adding one as an extreme
measure. Consider the cost to every user who encounters it.

Change existing functionality only when users have options to preserve the
existing functionality. Adding a field to preserve legacy behavior combines the
burden of the behavior change with the burden of another field. Compatibility
does not make that addition inexpensive or automatically justify it.

RefPacks does not need dedicated support for everything, but must never block
something from being possible. Preserve ways to accomplish needs beyond the
built-in controls. For example, separate summary and detailed_description fields
are not required to author those sections independently. Users can compile a
prompt into a template and pass it through the raw-prompt path.

RefPacks prepares references once for reuse as individual assets and complete
reference sets. It stores cached tensors and metadata. Preparing a pack neither trains
a LoRA nor converts tensors between model families.

Shared RefPacks owns containers, storage, grouping, roles, aliases, merging and
model-independent inspection. The H3 companion owns native H3 preparation,
prompt compilation, filtering, conditioning and temporal rules. Keep dependencies
in that direction. Shared runtime behavior must not require the H3 package.
Flux 2 and LTXV adapters remain experimental.

## Broad applicability of contributions

Separate what is useful to a particular user or project from what is broadly
useful across RefPacks workflows. A specialized need can be valid without
belonging in the shared project. Help users implement their own specialized
behavior when that is the appropriate scope.

Project changes should abstract the taxonomy to serve a wide range of situations.
For example, a guitar and a camera belong to different domains. The role `item`
covers both and many other objects. That wider utility is why item was added.
Look for a shared need across domains before proposing a new role.

Broad applicability does not remove the high barrier for new functionality or
the burden of additional node fields. A general abstraction still needs to
justify its productivity benefit and cost.

## Custom Metadata convention

Use the `custom_metadata` key/value container for arbitrary data
supplied by users or official extensions. Keep custom content inside that
container rather than adding individual fields to the main metadata structure.
Leave all existing metadata fields and their behavior unchanged.

Encourage namespaced keys, such as refpacks.creationdate or refpacks.h3.*.
The entire refpacks. namespace, including all subnamespaces, is reserved for
official extensions. Other namespaces are open to users and third-party
extensions without project allocation or approval.

A key's presence does not imply behavior. For example, refpacks.creationdate
can record when a pack was created without being required, interpreted or used
by generation. A namespace establishes ownership.
Custom Metadata provides a convention for arbitrary data. It does not move,
rename or replace existing operational fields.

### Optional pack defaults

Store Default Alias and Default Role as `refpacks.default_alias` and `refpacks.default_role` in
`custom_metadata`. Treat each independently. A missing or empty value leaves
the corresponding workflow value untouched.

The Viewer is the initial editing interface. Show these two defaults in a
dedicated section with inline text editing for alias and a dropdown for role.
After a successful Save RefPack operation, open the actual saved file for editing.
An explicit Viewer edit preserves tensors and unrelated metadata without a VAE.
Save RefPack's Overwrite setting governs whole-file replacement only.

Apply nonempty defaults to existing, unconnected Add RefPack widgets on direct
connection or deliberate pack selection through Load RefPack or Save RefPack,
and after saving edits to those defaults in the Viewer. Leave connected inputs
under workflow control. Preserve saved widget values on workflow restoration
and never reapply defaults during ordinary execution. Users can edit or clear
the populated values. Execution uses the resulting workflow values.

Keep Encode nodes outside this behavior. No new mode, reset control or dedicated
metadata writer is required. Future automation can use the same metadata convention.

## Compatibility and data integrity

- Preserve internal node IDs, socket/output ordering, saved widget behavior and
  version-1 asset/bundle formats. Proposals affecting these contracts must explain
  how existing functionality remains available. A migration proposal alone does
  not satisfy the requirement to preserve it.
- Protect user assets under models/refpacks and models/refpacks/references.
  Preserve explicit overwrite protection, atomic writes and lossless tensors.
- Preserve stable roles, subject IDs, reference order and prompt addressing.
  Workflow aliases are case-insensitive and omitted from saved bundles.
- Preserve raw structured prompts and official H3 control tags. Compilation,
  filtering and inspection must agree on the references actually sent.
- Preserve discovery under registry, source and legacy installation names and
  either package load order. Legacy compatibility in code is intentional.

## Code and maintenance

Make focused changes in the package that owns the behavior. Follow nearby code
and established public contracts. Avoid unrelated rewrites and new abstractions
without a concrete need. No particular formatter or new style convention is
mandated by this document.

Document behavior changes and update affected workflow examples. Verify native
ComfyUI integration contracts against actual source when changing them.
Use regression tests for meaningful behavior and compatibility risks.

Distinguish CPU tests with recording doubles, native-source comparisons, live
frontend checks and generation with real weights. Do not infer generation quality
from CPU tests or present saved validation logs as a fresh result.

## Contribution boundaries

Keep contributions focused on implementation, tests, architecture, example
workflows, installation, troubleshooting and technical documentation.
Do not commit credentials, generated caches, user assets or model weights.
Never install, configure, enable, invoke, use or suggest Git LFS. Keep files above
ordinary hosting limits out of Git and report the limit plainly.

Releases, registry uploads and publication remain maintainer-controlled.
