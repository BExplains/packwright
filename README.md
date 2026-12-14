# Packwright

Packwright helps you use RefPacks in ComfyUI. Tell it what you want to make, what you already have, and where you’re stuck. It can walk you through a workflow, adapt one you already use, or help you decide whether RefPacks will save you time.

## Try it

[Download Packwright](https://github.com/BExplains/packwright/archive/refs/heads/main.zip), extract the folder and open it in an assistant that can read Markdown. Start with a question like this.

> Read Roles/Packwright/packwright.md and act as Packwright. I have three photos of Mai and want to reuse her across five H3 shots. Show me what to connect, what to save and how to check it before I generate anything.

If your assistant supports Agent Skills, you can also install the entire extracted folder as `packwright` in its skills directory. Start a new session and ask `$packwright` for help. Packwright runs in your assistant. It goes outside ComfyUI’s custom nodes folder.

## What can I ask?

- “Can I save a character and an outfit separately, then swap outfits between shots?”
- “Can you adapt my workflow so I only prepare the references once?”
- “My saved pack looks right in the Viewer. Why does the prompt use the wrong character?”
- “Can I keep the same alias when I switch packs?”
- “Will using RefPacks make my H3 videos render faster?”

For troubleshooting, share the workflow or the relevant nodes, the exact error and what you expected. Packwright can give you steps to follow even without access to your ComfyUI installation.

## Will it make H3 faster or better?

RefPacks lets you prepare references once and reuse them. It doesn’t change H3 or the VAE. Reusing a saved pack can skip repeated encoding, and a bundle can save you time rebuilding a scene. The first save takes extra work, and loading files also takes time. If your workflow already caches the same inputs, you may see little difference.

For a fair comparison, use the same inputs and settings. Measure the first preparation and a repeat run separately. Check how much time you spend setting up each shot as well as how long generation takes.

## Want to change RefPacks?

Ask [Packdev](https://github.com/BExplains/packdev) for help building an extension, fixing a bug in the code or preparing a contribution.
