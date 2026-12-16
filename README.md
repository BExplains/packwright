# Packwright: Preview Edition

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/packwright-bexplains-color-dark.svg">
  <img src="assets/packwright-bexplains-color-light.svg" alt="Packwright by BExplains" width="365">
</picture>

Packwright helps you use RefPacks in ComfyUI. Tell it what you want to make, what you already have, and where you’re stuck. It can walk you through a new workflow, adapt one you already use, or help you troubleshoot a shot.

## Try it

[Download Packwright](https://github.com/BExplains/packwright/archive/refs/heads/main.zip), extract the folder and open it in an assistant that can read Markdown. Start with a question like this.

> Read Roles/Packwright/packwright.md and act as Packwright. I have three photos of Mai and want to reuse her across five H3 shots. Show me what to connect, what to save and how to check it before I generate anything.

If your assistant supports Agent Skills, you can also install the entire extracted folder as `packwright` in its skills directory. Start a new session and ask `$packwright` for help. Packwright runs in your assistant. It goes outside ComfyUI’s custom nodes folder.

## What can I ask?

- “Can I save a character and an outfit separately, then swap outfits between shots?”
- “Can you adapt my workflow so I only prepare the references once?”
- “My saved pack looks right in the Viewer. Why does the prompt use the wrong character?”
- “Can I keep the same alias when I switch packs?”

For troubleshooting, share the workflow or the relevant nodes, the exact error and what you expected. Packwright can give you steps to follow even without access to your ComfyUI installation.

## Model guides

Packwright loads the [general guide](Roles/Packwright/packwright-knowledge.md) and [core RefPacks guide](knowledge/refpacks-knowledge.md) upfront, then searches and reads additional guides in `knowledge/`—such as [MiniMax H3](knowledge/h3-knowledge.md), [Flux 2](knowledge/flux-2-knowledge.md), and [RefMods comparison](knowledge/refmods-comparison-knowledge.md)—only when relevant to the user's question or workflow. To add a guide, place a Markdown file named `<model>-knowledge.md` (or `<topic>-knowledge.md`) directly in `knowledge/`. Start with the model or topic name and explain which workflows the guidance applies to. For example, future guides could use `qwen-image-edit-knowledge.md` or `ltxv-knowledge.md`.

Start a fresh assistant session after changing the files. If your ComfyUI extension uses a snapshot, refresh it manually from the updated skill folder.

## Local knowledge

In ComfyUI, open **Settings → Local knowledge**. Personal notes apply everywhere. Project notes apply only to the selected project and take priority. Your current request comes first.

Packwright saves projects, conversations and notes in the active ComfyUI profile. The default location is `ComfyUI/user/default/packwright/`. Back up this folder as a unit. A standalone assistant with file access can use the same folder when you point it to your profile and active project. Keep it outside the skill checkout. The selected model provider receives relevant notes when you chat, so leave out secrets.

## Want to change RefPacks?

Ask [Packdev](https://github.com/BExplains/packdev) for help building an extension, fixing a bug in the code or preparing a contribution.

## Connect this agent to ComfyUI

From this agent folder run `python install_connector.py "<ComfyUI custom_nodes directory>" --connector-source "<extracted ComfyUI-Packwright connector directory>"`. The test distribution bundles the connector, so you can omit `--connector-source` there. The installer records this agent folder in the connector. Restart ComfyUI yourself after first installing the connector. To switch agents later use **Gear → Packwright agent → Use this folder**. The next chat request reads the selected Markdown files.

For standalone Codex or OpenCode, open the desired agent folder as the workspace, start a fresh session and ask it to read that folder’s SKILL.md. ComfyUI’s selection governs requests sent from its sidebar.
