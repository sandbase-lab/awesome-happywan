# HappyWan prompt guide: how to prompt for a clip

English · [简体中文](zh-CN/prompt-guide.md) · [← Back to the collection](../README.md)

HappyWan is a text-to-video model: you write a prompt, it renders a clip. There is no code and no recording step — the prompt is the whole interface, so everything that used to be a page description becomes a shot description.

The patterns below come from the posts in this collection whose creators shared a prompt — fourteen on launch day. Several of those posts are partial (the opening lines, with the rest in a reply), so each pattern quotes only what the post actually shows and links to it. **The guide grows with the collection**: when more creators publish full prompts, the patterns here get replaced with better examples rather than padded with generic advice.

## 1. Put the length, the aspect and the shot count in the first line

HappyWan's pitch is one long multi-shot take, and the creators who got good results wrote that into the opening sentence:

- "Alibaba's new AI video model can generate up to 45 seconds of multi-shot video in 1080p in a single pass" — [@azed_ai][azed], describing what he tested.
- "single 45-second sequence" — [@Malzahran2][malz], opening a continuous tracking shot through Egypt.
- "This 45-second video was one prompt" — [@tolik12308][tolik], on a fantasy battle.
- "up to 45 seconds in one pass, with multiple shots following the same story" — [@marcusyul][marcus], who shot a full ad from one prompt.

The vertical briefs say the ratio instead of the length: "Create a hyper-realistic 10-second vertical 9:16 fitness video" ([@simonecanciello][simone]) and "a raw 5-second vertical 9:16 iPhone front-camera video" ([@akx][akx]). Both are short on purpose — a hook, not a film.

## 2. Give it one image and say it is the only reference

The strongest identity results here pass a single still and close the door on everything else:

- "Use {image1} as the exclusive reference for her identity, facial features, body proportions, skin texture, hairstyle and" ([@simonecanciello][simone]) — the prompt goes on to name the outfit and setting.
- "Use {image1} as the sole reference for her face, skin pores, hair, necklace, nose stud, and pink lace tank top" ([@akx][akx]).
- "Strictly follow the uploaded character reference…" ([@BubbleBrain][bubble]), with "a single character in a single continuous frame. No split screens."

Creators disagree on how many references the model takes — 70 ([@azed_ai][azed], [@Timmysofine][timmy]) or 75 ([@rourke][rourke]) — but the working examples use one and say so. "Exclusive" and "sole" are doing real work: without them the model blends the face with whatever else it thinks fits the scene.

## 3. Time the cuts

A multi-shot clip is a small edit, and a few creators write it like one — timestamps for the beats that matter, in order:

- "→ 0:32 the core in its palm charges up / → 0:34 the punch" ([@naldzyul][nald]), in a 45-second mech-versus-kaiju piece.
- "seamless time transitions" through "ancient Giza" and on to the present, as one continuous shot ([@Malzahran2][malz]).

[@azed_ai][azed] lists "precise timestamp-based editing" as a model capability, which is the reason the timestamp style pays off here: the model is being asked for something it was trained to follow, not a workaround. You do not need to time every second — time the two or three beats a viewer would notice if they slipped.

## 4. Keep the same cast across the cuts

The failure mode of a long clip is a different person in every shot. The prompts that avoid it say who stays constant:

- "Shots planned automatically / Same characters every cut" — [@marcusyul][marcus], on an ad built from a single prompt.
- A 45-second music video for "a four-member K-pop girl group", with the characters defined once at the top of the prompt and the director's cue lines underneath ([@hckinz][hck]).
- "A single character in a single continuous frame. No split screens." ([@BubbleBrain][bubble]) — the negative constraint is as useful as the positive one.

## 5. Direct the camera, not just the subject

Describe where the camera is and what it does; the subject follows. The two most cinematic pieces in this collection are camera briefs first:

- "Camera starts low and fast over the Nile at sunrise, racing through ancient Giza" ([@Malzahran2][malz]).
- "street-level shots where you feel how big they are … dust and debris falling with real weight" ([@naldzyul][nald]) — a shot list written as staging notes rather than adjectives.

[@azed_ai][azed] counts "advanced camera control" among the model's features, so the vocabulary you would use on a real set (tracking shot, low angle, handheld) is the vocabulary to use here.

## 6. Write the audio in, and check the accents

HappyWan generates the soundtrack with the picture, and the creators who tested it rate the lip sync highly and the accents less so:

- "The best thing about HappyWan is the lip syncing, which was lacking in Seedance 2.5. It's really good." — [@hckinz][hck], whose prompt is laid out as "45-Second Commercial Music Video | Director's Cue Lines".
- "The result came out very crisp and clean, and the lip sync is perfect. I did not expect this level of quality from a single photo." — [@Timmysofine][timmy].
- "The only thing it got wrong was the accents, even though exact voice refs were used. But nailed the prompt." — [@TheRogueA1][rogue].

Practical reading: put the line in the prompt and expect the mouth to match it; if a specific accent is the point of the piece, check that before you spend the render, because one creator's voice references did not survive.

## 7. Hand the brief to an agent when you want a whole piece

Some of the best work here is not a prompt at all — it is an instruction to a model that then writes the prompt:

- "Connect Higgsfield MCP. Summarize all you info about Alex Mashrabov in 2026, then make a music video with HappyWan" — [@adilinthewild][adil], who calls the result a one-shot.
- "one photo of myself and one prompt" — [@Timmysofine][timmy], on a test that needed no more than that.
- [@rourke][rourke] keeps a public Notion page of his prompts and reports 45 seconds from up to 75 references; that is the pattern to copy when you want a repeatable house style rather than a one-off.

The trade: an agent brief buys you research and structure, and costs you control over the shot list. If the piece has to hit specific beats, write them yourself (§3).

## A prompt to start from

Fill in the brackets. It follows the patterns above and nothing else — no settings this collection does not document.

```text
[Length and format]. [Aspect ratio]. [Number of shots].

Subject: [who or what, described once, in enough detail to stay the same across cuts].
Reference: use [image1] as the sole reference for [face, hair, wardrobe, props]. Do not
blend it with anything else.

Shots:
1. [time] — [what happens], [camera: where it is and what it does].
2. [time] — [what happens], [camera].
3. [time] — [the beat the clip is built around].

Sound: [dialogue or lyric line], [music or ambience]. Mouths must match the line.

Constraints: [what must not change between cuts: the cast, the wardrobe, the light].
```

Try it in the [Lab video arena][arena] next to other models, or render it with the CLI as in the [tutorial](tutorial.md).

## Before you spend a render

Price bills per second of output and per resolution: $0.05/s at 480p, $0.10/s at 720p and $0.20/s at 1080p. A five-second vertical hook is $0.25 and a 45-second 1080p piece is $9.00 at list price. Creators quote the same floor — $0.25 for a five-second hook ([@akx][akx]), $0.50 for a ten-second vertical clip ([@simone][simone]) — so the cheap way to iterate on wording is a short 480p draft, and the expensive way is discovering a problem at 45 seconds in 1080p.

---

Quotes are short excerpts credited to their authors; follow the links for the full posts. Translations from other languages are ours.

[azed]: https://x.com/azed_ai/status/2130022490722414927
[simone]: https://x.com/simonecanciello/status/2129991220868813283
[adil]: https://x.com/adilinthewild/status/2130087220065579178
[bubble]: https://x.com/BubbleBrain/status/2129973905750446383
[akx]: https://x.com/akxstcyy/status/2130007220029198754
[rourke]: https://x.com/rourke_heath/status/2130009410613264568
[malz]: https://x.com/Malzahran2/status/2130013860358926745
[nald]: https://x.com/naldzyul/status/2130089822614061511
[marcus]: https://x.com/marcusyul/status/2130029669437333727
[hck]: https://x.com/hckinz/status/2130008117144592696
[tolik]: https://x.com/tolik12308/status/2130013903895621759
[rogue]: https://x.com/TheRogueA1/status/2130048131639488541
[timmy]: https://x.com/Timmysofine/status/2130077632926548439
[arena]: https://www.sandbase.ai/arena/text-to-video?models=alibaba%2Fhappywan%2Ftext-to-video&utm_source=github&utm_medium=docs&utm_campaign=awesome-happywan
