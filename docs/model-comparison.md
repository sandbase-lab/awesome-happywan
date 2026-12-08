# HappyWan vs Seedance 2.5: what is measured and what creators reported

English · [简体中文](zh-CN/model-comparison.md) · [← Back to the collection](../README.md)

Two kinds of evidence, kept apart:

1. **What we measured.** The Lab [Evals boards][evals] and the Lab [Pelican Test][pelican] run the same fixed inputs on every model and publish the result.
2. **What creators reported.** Head-to-heads and single runs posted on X with their own prompts, costs and verdicts. Useful context, not verified by us.

The honest summary is short: **there is no measured result for HappyWan yet, and every comparison below is creator-reported.** This page keeps that split visible instead of dressing one up as the other.

## What we measured

**No HappyWan row exists on the Lab Evals boards, and none on the Pelican Test.** The Evals boards carry text-model indices; the Pelican Test asks for an SVG of a pelican on a bicycle, which is a text-model task. Neither has a row for `alibaba/happywan/text-to-video`, so this list has no measured score, rank, speed figure or cost-per-task for HappyWan to quote.

That is a statement about the boards, not about the model: a video model's absence there says the comparison harness has not been extended to it, not that it scored badly.

We are not filling the gap with borrowed numbers. Quoting a neighbouring model's row as if it were HappyWan's — or reproducing rival video-model figures we cannot point to a dated snapshot for — would be exactly the failure this section exists to prevent. When a measured row appears, it goes here with its snapshot date, and the number will speak only for the build it was measured on.

Until then, check the boards yourself: [Evals][evals], [Pelican Test][pelican].

## What creators reported

The rival creators actually name is **Seedance 2.5**. HappyWan's announcement-day coverage mostly ran through Higgsfield, and the posts below compare against Seedance directly or describe a result in its terms. Numbers are as the creator stated them: one run each, different platforms, and the posters are launch-day boosters.

| Creator | Task | HappyWan | Claim about the rival | Verdict |
|---|---|---|---|---|
| [@akxstcyy][akx] | 5-second vertical 9:16 UGC hook from one still | $0.25, quoted as $0.05/sec | "first model i've tested that actually matches seedance quality at $0.05/sec" | Matches Seedance on quality at that price |
| [@rourke_heath][rourke] | 45-second piece, up to 75 references | — | "Happy WAN takes on Seedance 2.5 at 2.5x cheaper" | Cheaper, by his count |
| [@hckinz][hck] | 45-second, 3840×2160, 16:9, 24fps K-pop music video | — | Lip syncing "was lacking in Seedance 2.5" | Better lip sync than Seedance 2.5 |
| [@simonecanciello][simone] | 10-second vertical 9:16 fitness clip from one still | $0.50, quoted as $0.05/sec | — | "the cheapest AI video model just dropped" |
| [@Timmysofine][timmy] | One photo, one prompt | — | — | "very crisp and clean, and the lip sync is perfect"; 45 s per pass, up to 70 references |
| [@TheRogueA1][rogue] | Voice-reference test | — | — | "The only thing it got wrong was the accents, even though exact voice refs were used. But nailed the prompt." |

Solo runs and capability notes, without a rival:

- [@azed_ai][azed] tested it and lists the feature set he observed: up to 45 seconds of multi-shot 1080p in one pass, up to 70 image, video and audio references, timestamp-based editing, character and object replacement, camera control, style blending and visual effects.
- [@marcusyul][marcus] made a full ad from one prompt and reports shots planned automatically, the same characters in every cut, "real camera language" and sound design included.
- [@naldzyul][nald] built a 45-second mech-versus-kaiju sequence in the rain, timed to beats at 0:32 and 0:34.
- [@tolik12308][tolik] and [@Malzahran2][malz] both describe 45-second single-prompt pieces — a fantasy battle, and a continuous tracking shot through Egypt.
- [@BubbleBrain][bubble] calls it "an awesome model" after a beat-synchronized facial performance test.
- [@adilinthewild][adil] made a music video by instructing an agent, not by writing the prompt.

What the creator evidence supports, and what it does not:

- **The price claim is consistent with the list price.** Every creator quoting a rate says $0.05/sec, which is SandBase's 480p rate; their two examples ($0.25 for 5 s, $0.50 for 10 s) match that arithmetic exactly. The "2.5x cheaper" claim has no stated comparator price, so treat the multiplier as his estimate and the per-second rate as the checkable part.
- **Quality against Seedance rests on three posts**, two of which are framed as price wins and one of which is about lip sync. Nobody published a same-prompt side-by-side with both clips and both bills.
- **The reference count is not settled.** 70 ([@azed_ai][azed], [@Timmysofine][timmy]) against 75 ([@rourke_heath][rourke]). `sandbase inspect` is the reference for what the tool accepts.
- **Audio is the split result.** Lip sync is rated the best thing about it by two creators ([@hckinz][hck], [@Timmysofine][timmy]); accents failed one voice-reference test outright ([@TheRogueA1][rogue]).

## Rerun before you trust a comparison

The setup moves these results more than the model choice does: different platforms, one run per post, and prompts that were written by the same people reporting the result. Run the prompt yourself in the [video arena][arena] with two models selected and compare the clips and the price lines side by side. That is the only comparison whose conditions you control — see the [tutorial](tutorial.md).

## More measurements

- [Lab Evals boards][evals] — the measured text-model indices. Search for HappyWan to see the absence yourself.
- [Lab Pelican Test][pelican] — same prompt on every model, scored the same way; a text-model test, with no video rows.
- [All AI video collections on SandBase Lab][collections] — the same kind of list for other models.

---

Measured side: the Lab [Evals boards][evals] and [Pelican Test][pelican], read at the time of writing, neither carrying a HappyWan row. Creator side: their posts, linked, not independently verified.

[evals]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-happywan
[pelican]: https://www.sandbase.ai/arena/pelican-test?utm_source=github&utm_medium=docs&utm_campaign=awesome-happywan
[arena]: https://www.sandbase.ai/arena/text-to-video?utm_source=github&utm_medium=docs&utm_campaign=awesome-happywan
[collections]: https://www.sandbase.ai/lab/ai-videos?utm_source=github&utm_medium=docs&utm_campaign=awesome-happywan
[akx]: https://x.com/akxstcyy/status/2130007220029198754
[rourke]: https://x.com/rourke_heath/status/2130009410613264568
[hck]: https://x.com/hckinz/status/2130008117144592696
[simone]: https://x.com/simonecanciello/status/2129991220868813283
[timmy]: https://x.com/Timmysofine/status/2130077632926548439
[rogue]: https://x.com/TheRogueA1/status/2130048131639488541
[azed]: https://x.com/azed_ai/status/2130022490722414927
[marcus]: https://x.com/marcusyul/status/2130029669437333727
[nald]: https://x.com/naldzyul/status/2130089822614061511
[tolik]: https://x.com/tolik12308/status/2130013903895621759
[malz]: https://x.com/Malzahran2/status/2130013860358926745
[bubble]: https://x.com/BubbleBrain/status/2129973905750446383
[adil]: https://x.com/adilinthewild/status/2130087220065579178
