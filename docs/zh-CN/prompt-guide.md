# HappyWan 提示词写法：如何为视频提示词

[English](../prompt-guide.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)

HappyWan 是文生视频模型：写一段提示词，它直接产出视频。没有代码，也没有录制环节——提示词就是全部接口，所以过去用来描述网页的部分，现在都变成描述镜头。

下面的写法来自本合集中公开了提示词的作者帖子——发布当天有十四条。其中好几条只是片段（开头几行，全文在回复里），因此每条写法只引用帖子实际写出的部分，并链接到原帖。**这份写法会随合集一起长**：等更多作者公开完整提示词，这里会用更好的例子替换，而不是用通用建议凑数。

## 1. 第一行就写清时长、画幅和镜头数

HappyWan 的卖点是一次生成长的多镜头片段，拿到好效果的作者都把这一点写进了第一句：

- "Alibaba's new AI video model can generate up to 45 seconds of multi-shot video in 1080p in a single pass"（阿里巴巴的新视频模型一次生成最长 45 秒、1080p 的多镜头视频）——[@azed_ai][azed] 在描述他的测试。
- "single 45-second sequence"（一条 45 秒的长镜头）——[@Malzahran2][malz] 穿越埃及的连续跟踪镜头就是这样开头的。
- "This 45-second video was one prompt"（这条 45 秒视频只用了一条提示词）——[@tolik12308][tolik]，奇幻战争场面。
- "up to 45 seconds in one pass, with multiple shots following the same story"（一次生成最长 45 秒，多个镜头讲同一个故事）——[@marcusyul][marcus]，用一条提示词做完整支广告。

竖屏的需求则写画幅而不是时长："Create a hyper-realistic 10-second vertical 9:16 fitness video"（做一条超写实的 10 秒 9:16 竖屏健身视频）（[@simonecanciello][simone]）、"a raw 5-second vertical 9:16 iPhone front-camera video"（一条原始质感的 5 秒 9:16 竖屏 iPhone 前置摄像头视频）（[@akx][akx]）。这两条都很短，是钩子，不是正片。

## 2. 只给一张图，并说明它是唯一参考

身份保持得最好的作品，都只传一张静帧，并且把其他可能性堵死：

- "Use {image1} as the exclusive reference for her identity, facial features, body proportions, skin texture, hairstyle and"（把 {image1} 作为她身份、五官、身材比例、皮肤质感、发型的唯一参考……）（[@simonecanciello][simone]）——后面继续写服装和场景。
- "Use {image1} as the sole reference for her face, skin pores, hair, necklace, nose stud, and pink lace tank top"（把 {image1} 作为她面部、毛孔、头发、项链、鼻钉和粉色蕾丝背心的唯一参考）（[@akx][akx]）。
- "Strictly follow the uploaded character reference…"（严格遵循上传的角色参考……）（[@BubbleBrain][bubble]），再加上 "a single character in a single continuous frame. No split screens."（单角色、单连续画面，不要分屏）。

作者们对模型能接受多少参考意见不一——70 个（[@azed_ai][azed]、[@Timmysofine][timmy]）或 75 个（[@rourke][rourke]）——但真正跑通的例子都只用一张，并且明说。"exclusive"（唯一）和 "sole"（仅有）这两个词是有作用的：不写，模型就会把这张脸和它认为合适的其他东西混在一起。

## 3. 给切镜定时间点

多镜头片段本身就是一次小剪辑，有几位作者就是按剪辑的方式写的——按顺序写出关键节拍的时间戳：

- "→ 0:32 the core in its palm charges up / → 0:34 the punch"（0:32 掌心的核心开始充能／0:34 出拳）（[@naldzyul][nald]），在一段 45 秒的机甲对怪兽里。
- "seamless time transitions"（无缝的时间转场），从"ancient Giza"（古吉萨）一路到现代，作为一条连续镜头（[@Malzahran2][malz]）。

[@azed_ai][azed] 把 "precise timestamp-based editing"（精确的时间戳剪辑）列为模型能力，这也是时间戳写法在这里奏效的原因：你要求的正是它被训练来做的事，而不是绕路。不需要给每一秒标时间，标出让观众一眼能看出错位的那两三个节拍就够了。

## 4. 让每个镜头里是同一批角色

长片段最典型的失败，是每个镜头换一个人。能避开这一点的提示词，都会写明谁保持不变：

- "Shots planned automatically / Same characters every cut"（镜头自动规划／每一刀都是同一批角色）——[@marcusyul][marcus]，用一条提示词做的广告。
- 一条 45 秒的音乐视频，主角是 "a four-member K-pop girl group"（四人 K-pop 女团）；角色在提示词开头定义一次，下面是导演提示行（[@hckinz][hck]）。
- "A single character in a single continuous frame. No split screens."（单角色、单连续画面，不要分屏）（[@BubbleBrain][bubble]）——否定式的约束和肯定式的一样有用。

## 5. 写镜头，而不只是写主体

写清摄影机在哪、怎么运动，主体自然会跟上。本合集里最有电影感的两条，首先是镜头说明：

- "Camera starts low and fast over the Nile at sunrise, racing through ancient Giza"（镜头从日出时的尼罗河上空低空快速掠过，穿过古吉萨）（[@Malzahran2][malz]）。
- "street-level shots where you feel how big they are … dust and debris falling with real weight"（街面视角，让人感觉到它们有多大……尘土和碎片带着真实的重量落下）（[@naldzyul][nald]）——像现场调度笔记一样的分镜，而不是形容词。

[@azed_ai][azed] 把 "advanced camera control"（高级镜头控制）算作模型特性，所以你在真实片场会用的词（跟踪镜头、低角度、手持）就是这里该用的词。

## 6. 把声音写进去，并检查口音

HappyWan 连声音一起生成，试过的作者高度评价对口型，对口音则差一些：

- "The best thing about HappyWan is the lip syncing, which was lacking in Seedance 2.5. It's really good."（HappyWan 最好的地方是对口型，这是 Seedance 2.5 欠缺的。真的很好。）（[@hckinz][hck]）——他的提示词按 "45-Second Commercial Music Video | Director's Cue Lines"（45 秒商业音乐视频｜导演提示行）排版。
- "The result came out very crisp and clean, and the lip sync is perfect. I did not expect this level of quality from a single photo."（结果非常干净锐利，口型完全对得上。我没想到一张照片能做到这个水平。）（[@Timmysofine][timmy]）。
- "The only thing it got wrong was the accents, even though exact voice refs were used. But nailed the prompt."（唯一出错的是口音，尽管用了准确的语音参考。但提示词本身完成得很好。）（[@TheRogueA1][rogue]）。

实用结论：把台词写进提示词，嘴型通常会对上；如果口音是这条片的重点，就在花掉这次渲染之前先确认——有一位作者的语音参考没有保住口音。

## 7. 想要完整成片时，把需求交给 agent

这里最好的一些作品甚至不是提示词，而是给模型的一条指令，让它去写提示词：

- "Connect Higgsfield MCP. Summarize all you info about Alex Mashrabov in 2026, then make a music video with HappyWan"（连接 Higgsfield MCP，汇总你关于 Alex Mashrabov 2026 年的所有信息，然后用 HappyWan 做一支音乐视频）（[@adilinthewild][adil]），他称之为一次生成。
- "one photo of myself and one prompt"（一张我自己的照片，一条提示词）（[@Timmysofine][timmy]），他的测试只需要这些。
- [@rourke][rourke] 把提示词公开放在 Notion 页面里，说 45 秒片段用了最多 75 个参考；想要可重复的固定风格、而不是一次性效果时，这是可以照搬的做法。

权衡是：交给 agent 能得到资料整理和结构，代价是对分镜失去控制。如果这条片必须踩准具体节拍，就自己写（§3）。

## 可以直接用的提示词

把方括号里的内容填上。它只用了上面这些写法，没有任何本合集没有记录过的参数。

```text
[时长和格式]。[画幅]。[镜头数]。

主体：[谁或什么，只描述一次，细节要足够让它在每个镜头里保持一致]。
参考：把 [image1] 作为 [面部、头发、服装、道具] 的唯一参考。不要与其他内容混合。

镜头：
1. [时间] —— [发生什么]，[镜头：在哪、怎么动]。
2. [时间] —— [发生什么]，[镜头]。
3. [时间] —— [这条片的关键节拍]。

声音：[台词或歌词]，[音乐或环境声]。嘴型必须对上。

约束：[镜头之间不能变的东西：角色、服装、光线]。
```

可以到 [Lab 视频竞技场][arena] 里和其他模型并排跑，或者照[教程](tutorial.md)用 CLI 渲染。

## 花钱渲染之前

价格按输出秒数和分辨率计费：480p 每秒 $0.05、720p 每秒 $0.10、1080p 每秒 $0.20。五秒竖屏钩子是 $0.25，45 秒 1080p 按标价是 $9.00。创作者报的也是同一个底价——五秒钩子 $0.25（[@akx][akx]）、十秒竖屏 $0.50（[@simone][simone]）——所以改措辞的便宜做法是先出短的 480p 草稿，贵的做法是到 45 秒 1080p 才发现问题。

---

引文均为短摘录并注明作者，完整帖子请点链接。其他语言的翻译为我们所做。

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
