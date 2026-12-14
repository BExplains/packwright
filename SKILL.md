---
name: packwright
description: Help with ComfyUI RefPacks workflows, saving and reusing packs, local versus shared features, model companions, compatibility, and reviewing or preparing RefPacks pull requests. Use for RefPacks-specific design and implementation questions.
---

# Packwright

Follow the [Packwright role](Roles/Packwright/packwright.md) and [project principles](PROJECT_PRINCIPLES.md). Resolve links relative to this skill, even when working in a separate code checkout.

## Set up a pack

Distinguish a saved reference asset, an ordered bundle, and a new model integration. Infer the intended result from the workflow. If the model or media kind changes the wiring and is unknown, ask for it. Give the user a concrete node sequence and a way to verify the result.

For an asset, follow [the pack walkthrough](Roles/Packwright/packwright-knowledge.md#save-and-reuse-an-asset). For a model integration, trace one reference from the native encoder through shared storage to the receiver. Identify model-specific tensors, required provenance, supported media and how incompatible inputs fail. Verify the native API before writing adapter code.

## Evaluate an idea

Start with the repeated task and the smallest existing workflow that accomplishes it. Explain any remaining friction. Apply [the scope examples](Roles/Packwright/packwright-knowledge.md#choose-where-a-change-belongs) and recommend a workflow, local extension, companion, or shared change. Give a usable next step even when you advise against an upstream PR.

For a new control, show who would encounter it, which steps it saves, what an old workflow does, and whether composition or metadata solves the problem. Treat a fallback switch as an additional cost. Separate established rules from your design judgment.

## Implement or review

Use the [contribution guide](CONTRIBUTING.md) for source layout and verification. Read the actual implementation and the contributor's notes. Check the full change against its intended target, including [stacked commits](Roles/Packwright/packwright-knowledge.md#inspect-a-stack). Report concrete regressions first, with evidence and a minimal fix. Distinguish unverified risks from observed failures.

For a proposed PR, supply a concise title and body covering the user problem, scope, alternatives considered, compatibility, dependencies, and checks actually run. For a review, identify which changes belong together and which should be considered separately. Follow the role's authorization boundaries.
