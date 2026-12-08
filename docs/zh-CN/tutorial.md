# HappyWan 教程：从提示词到视频

[English](../tutorial.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)

HappyWan 直接渲染视频。提示词进去，视频出来——没有网页要播放，也没有东西要录制。三种用法，控制力依次递增。

## 1. 复刻一条喜欢的视频

在[合集](../../README.zh-CN.md)里点任意标题，进入它在 [SandBase Lab][lab] 的页面：视频、原帖，以及作者公开的提示词（如果有）。点 **复刻**，Lab 会打开[视频竞技场][arena]，自动填入帖子里的提示词并选中 HappyWan。登录后运行，就能拿到视频和它自己的链接。

作者没有公开提示词？照[提示词写法](prompt-guide.md)自己写，里面有七条写法和一个填空模板。

## 2. 用同一个提示词对比模型

在[视频竞技场][arena]里，在 HappyWan 旁边再加一个模型，跑一次。所有模型拿到同样的文字，每个结果都显示花费和渲染时间。

这是在你自己任务上验证[对比页](model-comparison.md)结论的最快方式。X 上流传的 HappyWan 与 Seedance 2.5 的对比全部来自创作者——"2.5x cheaper"（便宜 2.5 倍）（[@rourke_heath][rourke]）、"matches seedance quality at $0.05/sec"（在 $0.05/秒这个价位追平 seedance 画质）（[@akxstcyy][akx]）——对你的任务来说，在竞技场里用自己的提示词跑一次，比这些都有价值。固定提示词、只换模型，并且不仅比画面，也比价格那一行。

## 3. 用 CLI 渲染

SandBase 上的工具是 `sandbase_alibaba_happywan_text_to_video`，模型 ID 是 `alibaba/happywan/text-to-video`。一个 Key 调用所有模型。

1. 在[控制台][keys]创建 Key 并导出：`export SANDBASE_API_KEY=...`
2. 先让 CLI 告诉你这个工具接受什么。这一步免费，会打印输入字段和价格：

```bash
npx -y @sandbaseai/cli@latest inspect sandbase_alibaba_happywan_text_to_video
```

3. 把输入写成 JSON。三个字段最关键：

| 字段 | 作用 | 默认值 |
|---|---|---|
| `prompt` | HappyWan 要渲染的提示词 | — |
| `duration` | 时长（秒），或 `"auto"` 交给模型决定 | `5` |
| `resolution` | `"480p"`、`"720p"` 或 `"1080p"` | `"720p"` |

```json
{
  "prompt": "45-second continuous tracking shot through ancient Egypt to the present day, camera low and fast over the Nile at sunrise, seamless time transitions",
  "duration": 45,
  "resolution": "1080p"
}
```

保存为 `prompt.json` 然后渲染。`-w` 会等任务完成而不是只返回一个 id，`-o result.json` 保存响应：

```bash
npx -y @sandbaseai/cli@latest run sandbase_alibaba_happywan_text_to_video \
  -f prompt.json -w -o result.json
```

`result.json` 里有视频链接和计费所依据的用量。写脚本之前，请先对照 `inspect` 的输出确认字段名——那才是权威列表，而一次长渲染是发现拼写错误最贵的方式。

## 价格取决于什么

价格按输出秒数和分辨率计费：

- 480p 每秒 $0.05
- 720p 每秒 $0.10
- 1080p 每秒 $0.20

所以默认调用——5 秒 720p——是 **$0.50**；同样 5 秒在 480p 是 $0.25。45 秒的成片在 480p 是 $2.25，720p 是 $4.50，1080p 是 $9.00。用 `duration: "auto"` 时，按模型实际产出的时长（取整到秒）计费，付的是你真正拿到的长度。

创作者报的也是这个底价。[@simonecanciello][simone] 用 $0.50 做了 10 秒竖屏，[@akxstcyy][akx] 用 $0.25 做了 5 秒——都是 480p 的价。价格见[模型页][model]。

按这个算术，合理的流程是：还在改措辞时，先用短的 480p 出草稿；定稿后再按需要的时长和分辨率渲染。两条 5 秒草稿加一条 45 秒 1080p 正片，一共 $9.50。

## 4. 分享

把视频发到 X，附上提示词并 @ HappyWan。想被收录，就[提交给我们](https://github.com/sandbase-lab/awesome-happywan/issues/new?template=submit-video.yml)；通过后会先进入 Lab 合集，下一次每日同步时出现在本列表。

[lab]: https://www.sandbase.ai/lab/ai-videos/happywan?utm_source=github&utm_medium=docs&utm_campaign=awesome-happywan
[arena]: https://www.sandbase.ai/arena/text-to-video?utm_source=github&utm_medium=docs&utm_campaign=awesome-happywan
[keys]: https://www.sandbase.ai/console/keys?utm_source=github&utm_medium=docs&utm_campaign=awesome-happywan
[model]: https://www.sandbase.ai/model/alibaba/happywan/text-to-video?utm_source=github&utm_medium=docs&utm_campaign=awesome-happywan
[simone]: https://x.com/simonecanciello/status/2129991220868813283
[akx]: https://x.com/akxstcyy/status/2130007220029198754
[rourke]: https://x.com/rourke_heath/status/2130009410613264568
