# MiniMax H3

Apply this guide to MiniMax H3 workflows only. Use `Roles/Packwright/packwright-knowledge.md` and `knowledge/refpacks-knowledge.md` for shared RefPacks concepts, saving, loading, viewing, and grouping packs. For RefMods comparisons or migration, see `knowledge/refmods-comparison-knowledge.md`.

## Choose a starting point

For H3 image generation, prefer the H3 image example over the first dance video example. For a character or outfit, start with the corresponding preparation workflow. Check the installed H3 companion and the matching model and VAE before suggesting a generation run.

Use **Encode H3 Image Refpack**, **Encode H3 Video Refpack** or **Encode H3 Audio Refpack** for the source media. A saved H3 reference remains tied to the compatible model family. Check the final reference mapping against the prompt. Use an alias such as `Mai` instead of reserving a numbered native tag such as `Subject 1` as an alias.

## Adapting existing H3 workflows

RefPacks is a drop-in replacement for the stock H3 text encoder (**Reference to Video** or **H3 Image Conditioning**):

- Replace the stock reference inputs and text encoder with your RefPack chain and **RefPack to H3 Encoder** (`BExplainsRefPackToH3`).
- Keep downstream nodes unchanged—conditioning guidance, **KSampler**, third-party timeline/context guidance (such as OBVPM), and infinite-length continuation subgraphs continue to work as usual.
- Feed ad-hoc (non-saved) media through the corresponding `Encode H3 ... Refpack` node and chain its output into `Add RefPack`.

## Build a short video with generated audio

For a single character, enable **Load RefPack**, connect it to **Add RefPack** with role `character`, and mention its alias in the prompt. With **Use only referenced** enabled, confirm the character appears in the final mapping.

For a small test, try Video mode, 320 × 320, 56 frames and 24 fps. With the matching H3 Ref2V four-step Turbo LoRA at strength 1, try **KSampler** with 4 steps, CFG 1, Euler, simple scheduler, denoise 1 and a fixed seed such as 0. Keep these sampler settings specific to that LoRA.

Before sampling, trace each connection back to the selected file. Check the H3 diffusion model, H3 text encoder (CLIP type `minimax`), and matching H3 RefPack encoder. A `VAE` socket alone cannot tell you which weights are loaded.

1. Send the same **KSampler** latent output to both **VAE Decode** (`VAEDecode`) and **VAE Decode Audio** (`VAEDecodeAudio`).
2. Connect the H3 **video** VAE to **RefPack to H3 Encoder** and **VAE Decode**. Load the H3 **audio** VAE separately for **VAE Decode Audio**.
3. If the workflow uses **H3 Audio VAE Compatibility** (`MiniMaxH3AudioVAECompatibility`), keep it between the audio VAE loader and the audio decoder. If it rejects the input, check for a video, LTX or other non-H3 audio model upstream. The stock H3 dance example connects the audio VAE directly.
4. Connect decoded images and decoded audio to **Create Video**, then connect its output to **Save Video**. If the saved clip is silent, check the audio link into **Create Video** first.

## Image generation in H3

The same RefPack workflow produces both video and still images across the H3 family (`H3 Image`, `ref2va`, and `fl2va`):

- Set **length** to `1–4` in Auto mode (or switch the generation mode explicitly to **Image** for 5+ independent images).
- Connect decoded images to **Preview Image** or **Save Image** instead of **Create Video**.
- Set output resolution to **at least 1 MP** (up to 16 MP if VRAM permits); sub-1 MP H3 still images look noticeably poor.
- `H3 Image` yields sharper stills, while `ref2va`/`fl2va` can also generate images with slightly softer detail.

## Reference count limits and VAE sizing quirks

- **No 9 / 10 / 12 reference limit:** The common 9-image / 3-video / 3-audio cap is a UI limit of ComfyUI's stock **Reference to Video** node, not an H3 model or RefPacks limit. H3 natively processes video as image frames (15s × 24 fps = 360 frames). RefPacks does not discard extra references; practical limits are VRAM, render time, and competing reference influence.
- **Image VAE vs. Video VAE reference sizing:** When encoding with the **H3 Image VAE**, RefPacks preserves stock H3 Image's ~2 MP / ~2000px long-side reference sizing behavior to prevent accidental multi-megapixel bloat. To bypass that limit for ultra-high-resolution image references, encode with the **H3 Video VAE** instead.
- **Compatible VAEs and H3 variants:** H3 Video and Image VAEs share compatible latent shapes and can be swapped. `PH3ImageVAE` is supported. Tiled VAE encoders/decoders work whenever tensor shapes match (community-tested at tile 512, overlap 64, temporal size 64, temporal overlap 8). `int8` VAEs can introduce subtle artifacts compared to FP16/FP32 VAEs; that is a VAE tradeoff, not a RefPacks effect.
- **H3 model variants & LoRAs:** Any standard H3 fine-tune or LoRA (`pi-H3`, `P-H3`, etc.) works by matching its standard model, CLIP, LoRA, and VAE setup (note: `P-H3` image quality has been inconsistent in early tests). **Plato's Keys** is incompatible with H3 RefPacks because it uses its own text encoder and degrades reference adherence.
- **Turbo LoRA resolution caveat:** 4-step Turbo LoRAs are best for fast low-res drafting (such as `0.1–0.2 MP`). At higher resolutions (`0.3–0.9 MP`), Turbo LoRAs can drop subject/location adherence and degrade audio; bypass the LoRA and use `16–28` steps for production quality.

## Prompt compiler, official tags, and auto-outfit

- **Compiled vs. raw prompts:** In default mode, write concise shot instructions using aliases or role tags; RefPacks places them in `detailed_description` and generates `subject_definitions` and `retention_analysis` automatically. Enable **Allow raw prompt** only when supplying or editing a full structured H3 prompt directly.
- **Official H3 control tags (v1.3.1+):** `<d>`, `</d>`, `<scenetrans>`, and `<cutoff>` are whitelisted and pass through untouched without enabling raw prompting. Unofficial angle-bracket tags (such as `<laughs/>` or `<i>`) are not official H3 syntax and will trigger missing-alias validation; use parentheses or non-angle delimiters instead.
- **Auto-outfit caveat:** Auto-outfit only binds automatically when there is **exactly one character and one outfit** AND **Use only referenced** is **`false`**. When **Use only referenced** is **`true`** (the default in v1.3+) or when multiple characters are present, bind outfits explicitly in the prompt (e.g., `<Mai> wears <Red Pantsuit>`).
- **Multi-character control:** H3 generally lays out subjects left-to-right in the order references appear. For paired motion (dancing, fighting, slapping), either prompt both characters against one motion clip (`<Rocky> slaps <Drago> as shown in <Motion 1>`) or drive one character with motion and prompt the second to react. For consistent character heights, supply a joint reference image showing both characters together or lock framing with a first-frame guide.

## Output dimensions

For `BExplainsRefPackToH3`, width and height must each be multiples of 16 and at least 64 pixels. Follow the runtime constraint even when the widget step is 8. For a square target of approximately 0.1 megapixels choose 320 × 320 (0.1024 MP). If separate `ComfyMathExpression` constants control the dimensions, set both expression strings to `320`. Preserve length for a size-only edit.

## Duration, playback, and motion timing

In Auto mode, lengths 1–4 select independent images. For video, H3 runs at 24 fps and rounds the requested frame count up to the next valid count of `5 + 17k`, where `k` is a nonnegative integer (`1s → 39`, `2s → 56`, `3s → 73`—3 seconds is only 1 frame off 72 frames at 24 fps). An already valid count stays unchanged.

- **Playback FPS pitfall:** Neither RefPacks nor H3 sets playback FPS. If **Create Video** is left at `30 fps` instead of `24 fps`, a 12-second (294-frame) generation plays in ~9.8 seconds and looks capped. Always verify **Create Video** FPS (`24 fps` for native H3 playback). For exactly two seconds at 25 fps, trim to two seconds at the native rate and convert to 25 fps, or trim to 50 frames and play at 25 fps if the speed change is acceptable. Verify the output path before promising a duration.
- **Video RefPack frame padding:** H3 does not ingest video natively—extract frames first with **Get Video Components** before connecting to **Encode H3 Video Refpack**. With the default **Pad Final Frame** policy, source clips that do not land on a `5 + 17k` boundary are padded by repeating the last frame (e.g., 68 source frames → 73 encoded frames, repeating frame 68 five times). Watch source video FPS (30 fps / 30.22 fps exports vs. H3's 24 fps) and trim padded frames with **Get Image From Batch** when comparing decoded packs.
- **End-of-clip pose snap-back:** When a motion reference is slightly shorter than the generated `5 + 17k` frame count, H3 tends to drift back toward the opening or neutral character pose during the tail frames. Match motion clips to `5 + 17k` frame counts, choose forgiving animations, or trim the tail in editing.
- **Motion sources & video-as-character:** For clean, permissively licensed motion clips, `Mesh2Motion.org` animations rendered to MP4 (e.g., via `BExplains/motion-glb-to-mp4-renderer`) on a high-contrast background work well even at `0.04 MP`. Avoid encoding full videos as character identity RefPacks—character sheets are much cheaper and cleaner; reserve video RefPacks for motion, mannerisms, or 360 location references.
- **Multi-shot timing:** In-prompt timestamp splits (`0s to 2s`, `2s to 4s`) inside one clip are imprecise because of H3's `5 + 17k` batching; prefer generating separate clips for controlled long-form scenes.

## First frame, last frame, keyframes, and continuation (Guidance vs. Reference)

Do **not** encode a first frame or last frame into a RefPack when you need frame-accurate locking or shot continuation.

- **Reference (RefPacks):** Creative inspiration (characters, outfits, style, motion).
- **Guidance (**Add H3 Guide**):** Timeline-locked conditioning that inserts exact frames directly onto the timeline as if H3 had already generated them.

To run FL2VA / keyframe / continuation workflows alongside RefPacks:

1. Build and run **RefPack to H3 Encoder** normally.
2. Chain one or more **Add H3 Guide** nodes on the conditioning output after the encoder: set `frame_index = 0` for the first frame, `frame_index = -1` for the last frame, or intermediate indices for keyframes (and trailing frames for seamless continuation).
3. **Do not prompt guided frames with `<Picture N>`:** Because guidance runs after text encoding, the text encoder cannot see guided frames; control them strictly through frame index.

## Audio and dialogue in H3

- **Turbo LoRA audio degradation:** 4-step Turbo LoRAs reliably produce static or "empty room" audio in H3. Remove the Turbo LoRA and use ~20 steps if generating audio in H3.
- **Recommended production workflow:** H3 is weak at music, cross-shot voice consistency, and combining ambient audio with dialogue. Generate voice or music externally (ElevenLabs, Chatterbox, YuE2, MiniMax Music 3) and either pass original audio from **Get Video Components** → **Create Video** or feed it into **Add H3 Guide** for audio-guided lipsync/body sync. Disconnect the Audio VAE when not generating H3 audio to save decode time.
- **Using an Audio RefPack for voice timbre:** Use a short (~3-second) voice sample and explicitly describe it as a voice reference in the prompt—for example: `<Mai> speaks with the voice, timbre, and intonation in <Mai's Voice>: "Welcome to Showdown Arena!"`. Simply attaching an Audio RefPack without describing it as timbre causes H3 to repeat the sample's literal dialogue. Do not use pseudo-XML speaker tags such as `<mai> "Hello" </mai>`.
- **Audio guidance binding limit:** Audio injected via conditioning guidance runs after text encoding, so `<Audio N>` tags cannot reliably bind separate voices to specific speakers in multi-speaker scenes.

## Edit the open workflow

Read the active canvas and installed node definitions before proposing edits. For a seed change, locate the actual **KSampler** and edit its `seed` widget by node ID, or follow a connected seed input to its source. Preserve unrelated values and links. Node IDs vary between workflows. Running a temporary copy leaves the open canvas unchanged. Confirm the canvas update and use ComfyUI’s connected execution path when a run is requested.

## Comparisons

When asked whether RefPacks itself makes H3 render faster or produce better results, lead with “No, it doesn’t change H3 or the VAE.” Explain any savings from reusing prepared references separately.
