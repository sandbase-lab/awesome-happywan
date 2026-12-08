"""Every model-specific value for this list. The other scripts are generic and read from here."""
import os

ORIGIN = os.environ.get('LAB_ORIGIN', 'https://www.sandbase.ai').rstrip('/')
SITE = 'https://www.sandbase.ai'  # public links in READMEs and docs always use the canonical host

SLUG = 'happywan'
REPO = 'sandbase-lab/awesome-happywan'

CFG = dict(
    slug=SLUG,
    kind='video',
    cli_tool='sandbase_alibaba_happywan_text_to_video',
    name='HappyWan',
    short='HappyWan',  # how the prose refers to the model after the first mention
    vendor='Alibaba',
    model_id='alibaba/happywan/text-to-video',
    repo=REPO,
    repo_url=f'https://github.com/{REPO}',
    campaign='awesome-happywan',
    lab_collection=f'{SITE}/lab/ai-videos/{SLUG}',
    lab_data=f'{ORIGIN}/lab/data/ai-videos/{SLUG}.json',
    media_prefix=f'{SITE}/lab/media/x/{SLUG}/',
    model_page=f'{SITE}/model/alibaba/happywan/text-to-video',
    arena=f'{SITE}/arena/text-to-video?models=alibaba%2Fhappywan%2Ftext-to-video',
    evals=f'{SITE}/leaderboards',
    pelican=f'{SITE}/arena/pelican-test',
    keys=f'{SITE}/console/keys',
    sandbox=f'{SITE}/landing/sandbox',
    lab_home=f'{SITE}/lab/',
    all_collections=f'{SITE}/lab/ai-videos',
    user_agent=f'awesome-happywan-sync/1.0 (+https://github.com/{REPO})',
    guide_patterns=7,  # numbered sections in docs/prompt-guide.md
    banner_title='Awesome HappyWan',
    banner_sub='Clips · prompts · tutorial · model comparison',
    # Finished pieces only on the banner: no other model's name, and no piece whose title
    # names the model itself (a launch-era title often does, and those cards read as ads).
    banner_skip=('opus', 'sonnet', 'haiku', 'gpt', 'gemini', 'argon', 'deepseek', 'kimi', 'grok',
                 'qwen', 'glm', 'happywan'),
    not_affiliated={'en': 'Not affiliated with or endorsed by Alibaba.', 'zh-CN': '与阿里巴巴无隶属或背书关系。'},
    # No SandBase blog post on HappyWan existed when the list shipped. build_readme.py skips
    # the reading section while this is empty — do not invent links here.
    reading=[],
)

# README and prompt-index copy. Placeholders in {braces} are filled by build_readme.py
# ({name}, {short}, {model_id}, links such as {lab_stats} or {model_page}, counts {n}/{a}/{p}).
# Every fact here is sourced: the Lab collection's own posts (linked), `sandbase inspect`
# for alibaba/happywan/text-to-video, and the collection's prompt-shared posts, which are the
# only place this list's cost and capability figures come from — there is no Evals row yet.
COPY = {
    'en': {
        'switch': 'English · [简体中文](README.zh-CN.md)',
        'tagline': 'A curated list of **HappyWan clips**: videos, prompts and demos made with HappyWan, Alibaba\'s text-to-video model, announced on December 7, 2026. Multi-shot sequences up to 45 seconds, vertical UGC hooks, music videos, anime comedy, action set pieces and product ads, most of them generated from one prompt — often with a single reference image — each one credited to its creator and linked to the original post.',
        'alt': 'Awesome HappyWan: clips, prompts, tutorial and model comparison',
        'stats': '**{n} clips** from **{a} creators** · **{p}** with the creator\'s prompt · synced daily from [SandBase Lab]({lab_stats})',
        'start': 'Start here',
        'start_rows': [
            ('Watch the clips', '[Browse by category](#contents) below, or [play them full-size on SandBase Lab]({lab_quickstart})'),
            ('Copy a prompt', '[Prompt index](docs/prompts.md): every clip that comes with its prompt'),
            ('Write your own prompt', '[Prompt guide](docs/prompt-guide.md): {guide_patterns} patterns and a fill-in template'),
            ('Make a clip', '[Tutorial](docs/tutorial.md): prompt → clip, with Recreate, the video arena and the SandBase CLI'),
            ('Pick a model', '[HappyWan vs. Seedance 2.5, on the evidence that exists](docs/model-comparison.md)'),
            ('Try it now', '[Run HappyWan in the video arena]({arena_quickstart}), next to other models'),
        ],
        'goal': 'I want to…', 'where': 'Go to',
        'how': 'Click a preview to play the clip. Click a title for the post, the prompt and **Recreate** on SandBase Lab. **@handle** links to the creator\'s post on X.',
        'contents': 'Contents',
        'featured': 'Featured',
        'show_all': 'Show all {n}',
        'recreate': 'Recreate a clip with {name}',
        'recreate_body': [
            'Every clip page on [SandBase Lab]({lab_recreate}) has a **Recreate** button: it opens the [video arena]({arena_quickstart}) with the post\'s prompt loaded and {name} selected. Run it, and the clip comes back with its own URL.',
            '',
            'With the CLI, {name} is `{model_id}` on SandBase, tool `sandbase_alibaba_happywan_text_to_video`. Put a prompt in `prompt.json`, create a key in the [console]({keys}), and run:',
        ],
        'recreate_after': '`-w` waits for the render and `-o result.json` saves the job, the clip URL and the usage the price is computed from. Duration and resolution are the two fields that decide the bill — see [pricing]({model_page}) and the [tutorial](docs/tutorial.md).',
        'prompt_tag': 'prompt',
        'more': '**[See all {n} on SandBase Lab →]({lab_section})**',
        'faq': 'FAQ',
        'faq_items': [
            ('What is HappyWan?', 'HappyWan is Alibaba\'s text-to-video model, announced on December 7, 2026 and served on SandBase as `{model_id}`. Creators describe one pass generating multi-shot sequences of up to 45 seconds and taking up to 70 image, video and audio references (@azed_ai, @Timmysofine); @rourke_heath counts 75 references. It also does timestamp-based editing, character and object replacement, camera control and style blending, per @azed_ai. Those capability figures are creator-reported — `sandbase inspect sandbase_alibaba_happywan_text_to_video` is the reference for what the tool accepts.'),
            ('How are these HappyWan clips made?', 'Prompt in, clip out. The model renders video directly — there is no page to record. Most clips here come from one prompt, many with a single reference image passed as `image1` (@simonecanciello, @akxstcyy), and several from a harness that assembled the prompt for the creator (@adilinthewild). See the [tutorial](docs/tutorial.md).'),
            ('Where do I find the prompt for a clip?', 'Clips tagged **prompt** come with the creator\'s prompt on their Lab page. The [prompt index](docs/prompts.md) lists all of them.'),
            ('How do I write a good HappyWan prompt?', 'State the length and the shot count first, give one reference image and say it is the only identity reference, time the cuts, keep the cast stable across them, and direct the camera rather than just the subject. Seven patterns with quoted prompts and a fill-in template: [prompt guide](docs/prompt-guide.md).'),
            ('How do I use the HappyWan API?', 'On SandBase the model is `{model_id}` and the CLI tool is `sandbase_alibaba_happywan_text_to_video`. One key works for every model: `npx -y @sandbaseai/cli@latest inspect sandbase_alibaba_happywan_text_to_video` prints the input fields and price, then `npx -y @sandbaseai/cli@latest run sandbase_alibaba_happywan_text_to_video -f prompt.json -w -o result.json` renders. See [Recreate](#recreate) and the [model page]({model_page}).'),
            ('Is HappyWan better than Seedance 2.5?', 'No measured answer exists yet: the Lab [Evals boards]({evals}) carry no HappyWan row and the Lab [Pelican Test]({pelican}) is a text model test, so nothing here scores either video model. The comparison is entirely creator-reported, and the creators who name a rival name Seedance 2.5. @akxstcyy calls it the first model that "actually matches seedance quality at $0.05/sec"; @rourke_heath puts it at 2.5x cheaper; @hckinz rates its lip sync above Seedance 2.5\'s. All three are single runs by interested parties. Details: [model comparison](docs/model-comparison.md).'),
            ('How much does one clip cost?', 'List price bills per second of output, by resolution: $0.05/s at 480p, $0.10/s at 720p and $0.20/s at 1080p, so a 5-second 480p clip is $0.25 and a 45-second 1080p piece is $9.00. Creators quote the same $0.05/s floor: $0.25 for a 5-second UGC hook (@akxstcyy) and $0.50 for a 10-second vertical clip (@simonecanciello).'),
            ('Can I reuse these clips?', 'No, not by default. They belong to their creators. See [MEDIA-RIGHTS](MEDIA-RIGHTS.md).'),
        ],
        'contribute': 'Suggest a clip',
        'contribute_body': 'Know a HappyWan creation that should be here? [Open a submission]({repo_url}/issues/new?template=submit-video.yml) with the original X post. Accepted posts are added on SandBase Lab and show up here on the next daily sync. If this list helped you, a ⭐ helps others find it.',
        'credits': 'Credits & rights',
        'credits_body': [
            'Every clip, prompt and post belongs to its creator. Cards credit the author and link to the original post. The MIT license covers this repository\'s scripts only. To correct a credit or remove a clip, see [MEDIA-RIGHTS](MEDIA-RIGHTS.md).',
            '{not_affiliated}',
        ],
        'footer': 'Maintained by [SandBase Lab]({lab_home}) · [All AI video collections]({all_collections})',
        'p_title': 'HappyWan prompts',
        'p_switch': 'English · [简体中文](zh-CN/prompts.md) · [← Back to the collection](../README.md)',
        'p_intro': '{n} HappyWan clips whose creators shared the prompt. Open one to read the prompt, watch the clip and **Recreate** it with {short} on SandBase Lab. New to prompting {short}? Start with the [prompt guide](prompt-guide.md).',
        'p_note': 'Each entry quotes the creator\'s post as published on X. On this collection that is often a partial prompt: several creators post the opening lines and put the rest in a reply, and some describe the workflow instead of pasting it. Open the post on X to read the thread. Posts keep the creator\'s language.',
        'p_watch': 'Watch',
        'p_open': 'Recreate on SandBase Lab',
    },
    'zh-CN': {
        'switch': '[English](README.md) · 简体中文',
        'tagline': '精选 **HappyWan 案例**合集：用 HappyWan（阿里巴巴的文生视频模型，2026 年 12 月 7 日发布）做出的视频、提示词和演示。包括最长 45 秒的多镜头片段、竖屏 UGC 广告、音乐视频、动画喜剧、动作场面和产品广告，大多由一条提示词生成——常常只带一张参考图——均注明作者并链接原帖。',
        'alt': 'Awesome HappyWan：视频、提示词、教程和模型对比',
        'stats': '共 **{n} 条视频**，来自 **{a} 位创作者** · **{p} 条**附作者提示词 · 每天从 [SandBase Lab]({lab_stats}) 同步',
        'start': '从这里开始',
        'start_rows': [
            ('看视频', '在下方 [按分类浏览](#contents)，或 [在 SandBase Lab 大屏播放]({lab_quickstart})'),
            ('复制提示词', '[提示词索引](docs/zh-CN/prompts.md)：所有附带提示词的视频'),
            ('自己写提示词', '[提示词写法](docs/zh-CN/prompt-guide.md)：{guide_patterns} 条写法和一个填空模板'),
            ('做一条视频', '[教程](docs/zh-CN/tutorial.md)：提示词 → 视频，含复刻、视频竞技场和 SandBase CLI'),
            ('选模型', '[HappyWan 对比 Seedance 2.5，基于现有证据](docs/zh-CN/model-comparison.md)'),
            ('马上试试', '[在视频竞技场运行 HappyWan]({arena_quickstart})，和其他模型并排对比'),
        ],
        'goal': '我想…', 'where': '去这里',
        'how': '点击预览图播放视频；点击标题前往 SandBase Lab 查看原帖、提示词，并一键 **复刻**；**@作者** 链接到 X 原帖。',
        'contents': '目录',
        'featured': '精选',
        'show_all': '展开全部 {n} 条',
        'recreate': '用 {name} 复刻视频',
        'recreate_body': [
            '[SandBase Lab]({lab_recreate}) 的每个视频页都有 **复刻** 按钮：打开[视频竞技场]({arena_quickstart})，自动填入帖子里的提示词并选中 {name}。运行后返回视频和它自己的链接。',
            '',
            '用 CLI 的话，{name} 在 SandBase 上的模型 ID 是 `{model_id}`，工具名 `sandbase_alibaba_happywan_text_to_video`。把提示词写进 `prompt.json`，在 [控制台]({keys}) 创建 Key，然后运行：',
        ],
        'recreate_after': '`-w` 等待渲染完成，`-o result.json` 保存任务、视频链接和计费所依据的用量。时长和分辨率这两个字段决定价格——价格见 [模型页]({model_page})，完整步骤见 [教程](docs/zh-CN/tutorial.md)。',
        'prompt_tag': '提示词',
        'more': '**[在 SandBase Lab 查看全部 {n} 条 →]({lab_section})**',
        'faq': '常见问题',
        'faq_items': [
            ('HappyWan 是什么？', 'HappyWan 是阿里巴巴的文生视频模型，2026 年 12 月 7 日发布，在 SandBase 上的模型 ID 是 `{model_id}`。创作者称它一次生成可产出最长 45 秒的多镜头片段，最多接受 70 个图片、视频和音频参考（@azed_ai、@Timmysofine）；@rourke_heath 说 75 个。据 @azed_ai，它还支持按时间戳剪辑、角色与物体替换、镜头控制和风格混合。这些能力数字都来自创作者，工具实际接受什么以 `sandbase inspect sandbase_alibaba_happywan_text_to_video` 为准。'),
            ('这些 HappyWan 视频是怎么做出来的？', '提示词进，视频出。模型直接渲染视频，不需要录制网页。这里的作品大多来自一条提示词，很多只带一张参考图，用 `image1` 传入（@simonecanciello、@akxstcyy）；也有几条是作者让 agent 帮忙写好提示词再跑的（@adilinthewild）。见 [教程](docs/zh-CN/tutorial.md)。'),
            ('在哪里找到视频的提示词？', '标有 **提示词** 的视频，其 Lab 页面上有作者的提示词。[提示词索引](docs/zh-CN/prompts.md) 列出了全部。'),
            ('怎么写好 HappyWan 提示词？', '先写清时长和镜头数，给一张参考图并声明它是唯一的身份参考，把切镜按时间点写出来，让角色在每个镜头里保持一致，并且直接写镜头语言而不只是写主体。七条写法、引用提示词和填空模板见 [提示词写法](docs/zh-CN/prompt-guide.md)。'),
            ('怎么调用 HappyWan API？', '在 SandBase 上模型是 `{model_id}`，CLI 工具是 `sandbase_alibaba_happywan_text_to_video`，一个 Key 调用所有模型：`npx -y @sandbaseai/cli@latest inspect sandbase_alibaba_happywan_text_to_video` 查看输入字段和价格，再用 `npx -y @sandbaseai/cli@latest run sandbase_alibaba_happywan_text_to_video -f prompt.json -w -o result.json` 渲染。见 [复刻](#recreate) 和 [模型页]({model_page})。'),
            ('HappyWan 比 Seedance 2.5 更强吗？', '目前没有实测结论：Lab [Evals 榜单]({evals}) 没有 HappyWan 这一行，Lab [Pelican Test]({pelican}) 是文本模型的测试，所以两款视频模型都没有分数。对比完全来自创作者，而提到对手的创作者说的都是 Seedance 2.5。@akxstcyy 称它是第一款"在 $0.05/秒这个价位真的追平 seedance 画质"的模型；@rourke_heath 说它便宜 2.5 倍；@hckinz 认为它的对口型强于 Seedance 2.5。三人都只跑了一次，且都与发布相关。详见 [模型对比](docs/zh-CN/model-comparison.md)。'),
            ('做一条视频要花多少钱？', '标价按输出秒数和分辨率计费：480p 每秒 $0.05、720p 每秒 $0.10、1080p 每秒 $0.20。因此 5 秒 480p 是 $0.25，45 秒 1080p 是 $9.00。创作者报的也是这个 $0.05/秒的底价：5 秒竖屏 UGC 钩子 $0.25（@akxstcyy），10 秒竖屏视频 $0.50（@simonecanciello）。'),
            ('可以转用这些视频吗？', '默认不可以，视频归作者所有。见 [MEDIA-RIGHTS](MEDIA-RIGHTS.md)。'),
        ],
        'contribute': '推荐作品',
        'contribute_body': '发现了应该收录的 HappyWan 作品？附上 X 原帖 [提交给我们]({repo_url}/issues/new?template=submit-video.yml)。通过后会先加入 SandBase Lab，下一次每日同步时出现在这里。觉得有用的话，点个 ⭐ 能让更多人看到。',
        'credits': '致谢与权利',
        'credits_body': [
            '所有视频、提示词和帖子归作者所有。每张卡片都注明作者并链接原帖。MIT 许可证只覆盖本仓库的脚本。更正署名或下架视频请见 [MEDIA-RIGHTS](MEDIA-RIGHTS.md)。',
            '{not_affiliated}',
        ],
        'footer': '由 [SandBase Lab]({lab_home}) 维护 · [全部 AI 视频合集]({all_collections})',
        'p_title': 'HappyWan 提示词',
        'p_switch': '[English](../prompts.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)',
        'p_intro': '共 {n} 条 HappyWan 视频，作者公开了提示词。打开即可查看提示词、观看视频，并在 SandBase Lab 上用 {short} 一键 **复刻**。第一次写 {short} 提示词？先看 [提示词写法](prompt-guide.md)。',
        'p_note': '每条都按 X 上发布的原文引用作者帖子。这个合集里常常只是部分提示词：有几位作者只发开头几行、把全文放在回复里，也有人描述的是工作流而不是提示词本身。请打开 X 原帖查看讨论串。帖子原文保留作者语言。',
        'p_watch': '观看',
        'p_open': '在 SandBase Lab 复刻',
    },
}

# Labels mirror shared/ai-videos.ts VIDEO_CATEGORIES in the Lab repo.
CATEGORIES = {
    '3d-scene': ('3D scenes', '3D 场景'),
    'motion-graphics': ('Motion graphics', '动效'),
    'game': ('Games', '游戏'),
    'ui-demo': ('Product UI', '产品界面'),
    'particles': ('Particles & shapes', '粒子与形状'),
    'data-viz': ('Charts & diagrams', '图表图解'),
    'kinetic-type': ('Kinetic type', '文字动效'),
    'explainer': ('Explainers', '讲解'),
    'launch-film': ('Launch films', '发布片'),
    'short-film': ('Short films', '短片'),
    'music-video': ('Music videos', '音乐视频'),
    'anime': ('Anime', '动画'),
    'action': ('Action', '动作'),
    'ad': ('Ads', '广告'),
    'comparison': ('Tests & comparisons', '测试对比'),
    'showcase': ('Model showcases', '模型展示'),
}


def utm(medium, content=None):
    q = f'utm_source=github&utm_medium={medium}&utm_campaign={CFG["campaign"]}'
    return q + (f'&utm_content={content}' if content else '')
