# HappyWan 对比 Seedance 2.5：实测了什么，创作者报告了什么

[English](../model-comparison.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)

两类证据，分开呈现：

1. **我们测到的。** Lab [Evals 榜单][evals] 和 Lab [Pelican Test][pelican] 用同一份固定输入跑每个模型，并公开结果。
2. **创作者报告的。** 发在 X 上的同提示词对比和单次运行，附他们自己的花费和结论。有参考价值，但我们没有验证。

诚实的总结很短：**HappyWan 目前没有任何实测结果，下面所有对比都来自创作者。** 本页把这个界线摆明，而不是把其中一类化妆成另一类。

## 我们测到的

**Lab Evals 榜单上没有 HappyWan 这一行，Pelican Test 上也没有。** Evals 榜单收录的是文本模型指数；Pelican Test 要求画一只骑自行车的鹈鹕，是一个文本模型任务。两者都没有 `alibaba/happywan/text-to-video` 的行，所以本列表没有 HappyWan 的实测分数、排名、速度或单任务成本可引用。

这是在说榜单，不是在说模型：视频模型不在榜上，只说明那套对比工具还没扩展到它，而不是它考得差。

我们不会用借来的数字填补这个空缺。拿邻近模型的榜上数据冒充 HappyWan 的，或者复述找不到带日期快照出处的对手视频模型数字，正是本页存在的意义所在——要避免的错误。等有了实测行，它会带着快照日期写在这里，而且那个数字只代表被测的那一个构建。

在那之前，可以自己去查：[Evals][evals]、[Pelican Test][pelican]。

## 创作者报告的

创作者真正点名的对手是 **Seedance 2.5**。HappyWan 发布当天的内容大多经由 Higgsfield 传播，下面的帖子要么直接与 Seedance 对比，要么用它的标准描述结果。数字按创作者自述：每人一次运行，平台不同，而且都是发布当天的吹捧者。

| 创作者 | 任务 | HappyWan | 关于对手的说法 | 结论 |
|---|---|---|---|---|
| [@akxstcyy][akx] | 一张静帧做 5 秒 9:16 竖屏 UGC 钩子 | $0.25，称 $0.05/秒 | "first model i've tested that actually matches seedance quality at $0.05/sec"（我测过的第一款在这个价位真正追平 seedance 画质的模型） | 在这个价位与 Seedance 画质相当 |
| [@rourke_heath][rourke] | 45 秒片段，最多 75 个参考 | — | "Happy WAN takes on Seedance 2.5 at 2.5x cheaper"（Happy WAN 以便宜 2.5 倍的价格对上 Seedance 2.5） | 按他的说法更便宜 |
| [@hckinz][hck] | 45 秒、3840×2160、16:9、24fps 的 K-pop 音乐视频 | — | 对口型 "was lacking in Seedance 2.5"（是 Seedance 2.5 的短板） | 对口型强于 Seedance 2.5 |
| [@simonecanciello][simone] | 一张静帧做 10 秒 9:16 竖屏健身视频 | $0.50，称 $0.05/秒 | — | "the cheapest AI video model just dropped"（最便宜的 AI 视频模型刚发布） |
| [@Timmysofine][timmy] | 一张照片、一条提示词 | — | — | "very crisp and clean, and the lip sync is perfect"（非常干净锐利，口型完全对得上）；一次最长 45 秒，最多 70 个参考 |
| [@TheRogueA1][rogue] | 语音参考测试 | — | — | "The only thing it got wrong was the accents, even though exact voice refs were used. But nailed the prompt."（唯一出错的是口音，尽管用了准确的语音参考。但提示词本身完成得很好。） |

单次运行和能力描述（没有对手）：

- [@azed_ai][azed] 测过之后列出了他观察到的能力：一次生成最长 45 秒 1080p 多镜头、最多 70 个图片／视频／音频参考、按时间戳剪辑、角色与物体替换、镜头控制、风格混合和视觉特效。
- [@marcusyul][marcus] 用一条提示词做出完整广告，说镜头自动规划、每一刀都是同一批角色、"real camera language"（真实的镜头语言）、还自带声音设计。
- [@naldzyul][nald] 做了 45 秒雨中的机甲对怪兽，0:32 和 0:34 踩着节拍。
- [@tolik12308][tolik] 和 [@Malzahran2][malz] 都描述了 45 秒单提示词作品——一场奇幻战争，和一条穿越埃及的连续跟踪镜头。
- [@BubbleBrain][bubble] 在做完一次节拍同步的面部表演测试后称它 "an awesome model"（很棒的模型）。
- [@adilinthewild][adil] 用指令让 agent 做了一支音乐视频，而不是自己写提示词。

创作者证据能支持什么、不能支持什么：

- **价格说法与标价一致。** 报价的创作者都说 $0.05/秒，这正是 SandBase 的 480p 单价；他们的两个例子（5 秒 $0.25、10 秒 $0.50）与该算术完全吻合。"便宜 2.5 倍"没有给出对手单价，所以把这个倍数当作他的估计，而每秒单价才是可核对的部分。
- **对 Seedance 的画质结论只靠三条帖子**，其中两条讲的是价格胜出，一条讲的是对口型。没有人发布过同提示词、双片双账单的并排对比。
- **参考数量没有定论。** 70 个（[@azed_ai][azed]、[@Timmysofine][timmy]）对 75 个（[@rourke_heath][rourke]）。工具实际接受什么以 `sandbase inspect` 为准。
- **声音是分裂的结果。** 两位创作者把对口型评为它最好的部分（[@hckinz][hck]、[@Timmysofine][timmy]）；口音在一位作者的语音参考测试里直接失败（[@TheRogueA1][rogue]）。

## 再次运行之前，别轻信对比

这些结果受设置的影响大于受模型选择的影响：平台不同、每帖一次运行，而且写提示词的人和报结果的人是同一个。自己在[视频竞技场][arena]里选两个模型跑同一段提示词，把画面和价格行并排比。那才是条件由你控制的对比——见[教程](tutorial.md)。

## 更多实测

- [Lab Evals 榜单][evals] —— 文本模型的实测指数。搜一下 HappyWan，自己确认它不在榜上。
- [Lab Pelican Test][pelican] —— 同一提示词跑每个模型、同一标准打分；这是文本模型测试，没有视频行。
- [SandBase Lab 全部 AI 视频合集][collections] —— 其他模型的同类列表。

---

实测一侧：写作时读取的 Lab [Evals 榜单][evals] 与 [Pelican Test][pelican]，均无 HappyWan 行。创作者一侧：他们的帖子，附链接，未经我们验证。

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
