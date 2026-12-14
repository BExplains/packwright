# Packwright

Packwright helps you build reusable RefPacks in ComfyUI and decide where a contribution belongs. Bring a workflow, an idea, a bug, or a pull request. You can start with a question before you write any code.

## Ask Packwright

[Download Packwright](https://github.com/BExplains/packwright/archive/refs/heads/main.zip), extract it, and open the folder in an assistant that can read Markdown files. Try this first.

> Read Roles/Packwright/packwright.md and act as Packwright. I reuse the same guitar in several shots. How do I prepare it once, and do I need an instrument role?

Packwright should walk you through saving an image pack, reusing it with the existing `item` role, and choosing a recognizable alias. If you also need instrument-specific behavior, ask for a local implementation. A shared proposal needs a benefit that carries across projects.

### Use it as a skill

If your assistant supports Agent Skills, install this whole folder as `packwright` in its skills directory. Keep the Markdown files together. For example, with Codex you can clone it directly into your personal skills directory.

```sh
git clone https://github.com/BExplains/packwright.git ~/.agents/skills/packwright
```

Start a new session and try any of these prompts.

| Goal | Prompt |
| --- | --- |
| Build a pack | “$packwright I have three photos of one character and an H3 workflow. Show me the connections, where to save, and how to check the result.” |
| Avoid repetitive work | “$packwright I keep typing the same alias. Can I set a default and still override it for one shot?” |
| Decide where code belongs | “$packwright We need a studio asset ID. Compare a local extension with a shared field and show the smallest working option.” |
| Design a companion | “$packwright My model uses its own reference slots. Which parts can reuse shared storage, and what must my adapter own?” |
| Review a PR | “$packwright Review this diff against the project principles. Check old workflows and tell me which other commits would land.” |

Packwright runs in your assistant. Keep it separate from ComfyUI's custom nodes and from the source repositories. No GitHub account or model weights are needed for a design discussion.

## From idea to pull request

Describe what you do today, where you lose time, and what should stay unchanged. For implementation, give Packwright access to the relevant checkout. For review, provide a PR link or a diff and its base. Remove private paths and personal data from examples.

> My checkout is at [path]. Inspect the current implementation and propose the smallest change. If it belongs upstream, prepare the patch, tests, and a PR description locally.

For example, a PR for a studio asset ID should explain who needs the ID, how it survives saving and loading, and why a local metadata key would be insufficient.

Read the [project principles](PROJECT_PRINCIPLES.md) to see how proposals are evaluated. The [contribution guide](CONTRIBUTING.md) covers checkout layout, test commands, and review. To improve Packwright itself, propose a change here with an example question and the advice you expected.
