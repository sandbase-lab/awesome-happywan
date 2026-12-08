# HappyWan tutorial: from prompt to clip

English · [简体中文](zh-CN/tutorial.md) · [← Back to the collection](../README.md)

HappyWan renders video directly. A prompt goes in, a clip comes out — there is no page to play and nothing to record. Three ways to run it, in increasing order of control.

## 1. Recreate a clip you like

Open any title in the [collection](../README.md) to reach its page on [SandBase Lab][lab]: the clip, the original post and, where the creator shared one, the prompt. Press **Recreate**. Lab opens the [video arena][arena] with the post's prompt loaded and HappyWan selected. Sign in, run it, and the clip comes back with its own URL.

No prompt shared? The [prompt guide](prompt-guide.md) has seven patterns and a fill-in template.

## 2. Compare models on the same prompt

In the [video arena][arena], add another model next to HappyWan and run once. Every model gets the same words, and each result shows its cost and render time.

This is the fastest way to check a claim from the [comparison page](model-comparison.md). The comparison between HappyWan and Seedance 2.5 that circulates on X is entirely creator-reported — "2.5x cheaper" ([@rourke_heath][rourke]), "matches seedance quality at $0.05/sec" ([@akxstcyy][akx]) — and one run of your own prompt in the arena is worth more than any of those for your task. Keep the prompt fixed, change only the model, and compare the price line, not just the picture.

## 3. Render from the CLI

The tool on SandBase is `sandbase_alibaba_happywan_text_to_video`; the model id is `alibaba/happywan/text-to-video`. One key works for every model.

1. Create a key in the [console][keys] and export it: `export SANDBASE_API_KEY=...`
2. Ask the CLI what the tool accepts. This call is free, and it prints the input fields and the price:

```bash
npx -y @sandbaseai/cli@latest inspect sandbase_alibaba_happywan_text_to_video
```

3. Write the input as JSON. Three fields matter:

| Field | What it does | Default |
|---|---|---|
| `prompt` | the text HappyWan renders | — |
| `duration` | clip length in seconds, or `"auto"` to let the model choose | `5` |
| `resolution` | `"480p"`, `"720p"` or `"1080p"` | `"720p"` |

```json
{
  "prompt": "45-second continuous tracking shot through ancient Egypt to the present day, camera low and fast over the Nile at sunrise, seamless time transitions",
  "duration": 45,
  "resolution": "1080p"
}
```

Save that as `prompt.json` and render. `-w` waits for the job to finish instead of returning an id, and `-o result.json` saves the response:

```bash
npx -y @sandbaseai/cli@latest run sandbase_alibaba_happywan_text_to_video \
  -f prompt.json -w -o result.json
```

`result.json` holds the clip URL and the usage the bill is computed from. Confirm the field names against the `inspect` output before you script this — it is the authoritative list, and a long render is an expensive way to discover a typo.

## What the bill depends on

Price is per second of output, by resolution:

- $0.05 per second at 480p
- $0.10 per second at 720p
- $0.20 per second at 1080p

So the default call — 5 seconds at 720p — is **$0.50**, and the same 5 seconds at 480p is $0.25. A 45-second piece costs $2.25 at 480p, $4.50 at 720p and $9.00 at 1080p. With `duration: "auto"`, the bill uses the length the model actually produced (rounded to whole seconds), so you pay for what you got.

Creators quote the same floor. [@simonecanciello][simone] made a 10-second vertical clip for $0.50 and [@akxstcyy][akx] a 5-second one for $0.25 — both at the 480p rate. Prices are on the [model page][model].

That arithmetic suggests the workflow: draft short and cheap at 480p while you are still changing the wording, then re-render the final prompt at the length and resolution you want. Two 5-second drafts plus one 45-second 1080p master costs $9.50.

## 4. Share it

Post your clip on X with the prompt and mention HappyWan. To have it added here, [submit it](https://github.com/sandbase-lab/awesome-happywan/issues/new?template=submit-video.yml); accepted posts go into the Lab collection and show up in this list on the next daily sync.

[lab]: https://www.sandbase.ai/lab/ai-videos/happywan?utm_source=github&utm_medium=docs&utm_campaign=awesome-happywan
[arena]: https://www.sandbase.ai/arena/text-to-video?utm_source=github&utm_medium=docs&utm_campaign=awesome-happywan
[keys]: https://www.sandbase.ai/console/keys?utm_source=github&utm_medium=docs&utm_campaign=awesome-happywan
[model]: https://www.sandbase.ai/model/alibaba/happywan/text-to-video?utm_source=github&utm_medium=docs&utm_campaign=awesome-happywan
[simone]: https://x.com/simonecanciello/status/2129991220868813283
[akx]: https://x.com/akxstcyy/status/2130007220029198754
[rourke]: https://x.com/rourke_heath/status/2130009410613264568
