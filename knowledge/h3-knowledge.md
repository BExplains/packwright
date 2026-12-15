# MiniMax H3

Apply this guide to H3 workflows only. Use the shared Packwright guide for saving, loading and grouping packs.

## Choose a starting point

For H3 image generation, prefer the H3 image example over the first dance video example. For a character or outfit, start with the corresponding preparation workflow. Check the installed H3 companion and the matching model and VAE before suggesting a generation run.

Use **Encode H3 Image Refpack**, **Encode H3 Video Refpack** or **Encode H3 Audio Refpack** for the source media. A saved H3 reference remains tied to the compatible model family. Check the final reference mapping against the prompt. Use an alias such as `Mai` instead of reserving a numbered native tag such as `Subject 1` as an alias.

## Output dimensions

For `BExplainsRefPackToH3`, width and height must each be multiples of 16 and at least 64 pixels. Follow the runtime constraint even when the widget step is 8. For a square target of approximately 0.1 megapixels choose 320 × 320 (0.1024 MP). If separate `ComfyMathExpression` constants control the dimensions, set both expression strings to `320`. Preserve length for a size-only edit.

## Duration and playback

In Auto mode, lengths 1–4 select independent images. For video, H3 runs at 24 fps and rounds the requested frame count up to the next valid count of 5 + 17k, where k is a nonnegative integer. An already valid count stays unchanged.

A request for 50 frames produces 56 native frames. For exactly two seconds at 25 fps, trim to two seconds at the native rate and convert to 25 fps, or trim to 50 frames and play at 25 fps if the speed change is acceptable. Verify the output path before promising a duration.

## Comparisons

When asked whether RefPacks itself makes H3 render faster or produce better results, lead with “No, it doesn’t change H3 or the VAE.” Explain any savings from reusing prepared references separately.
