# Awesome GEO Stack [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> 精选 GEO（生成式引擎优化）全栈资源：Agent Skills、开源工具、代码与官方文档，助你在 AI 搜索中获得可见性与引用。

[English](README.md) | 简体中文

Generative Engine Optimization（GEO，生成式引擎优化）是一套让内容在 ChatGPT、Google AI Overviews、Google AI Mode、Perplexity、Gemini、Claude、Copilot 等生成式搜索引擎的回答中可被发现、可被检索、可被引用的方法。本列表围绕三个原则组织：

- Skills 打头阵：可安装的 Agent Skills 排在首位，因为它们把 GEO 方法变成编码智能体里可重复执行的工作流。
- 开源优先：主要章节只收录开源的工具、代码与系统；商业平台集中放在明确标注的附录。
- 官方文档优先：文档章节只链接搜索引擎与 AI 平台的第一方来源。

元信息：每个条目末尾带一段紧凑的快照，例如 ★ 36k · MIT · 更新于 2026-12 · Claude Code / Codex。Stars、License 与最近提交时间来自 GitHub API，引用量来自 OpenAlex，其余人工字段的定义见 contributing.md。所有快照按月刷新，当前快照月份为 2026-12。

按你的目标选择阅读路径：

- 想给 Claude Code、Codex、Cursor 等编码智能体装一个 GEO 技能？从 Agent Skills 开始。
- 想找可二次开发的库、linter、命令行工具或 MCP 服务器？从开源工具与代码开始。
- 想自部署 AI 可见性监测或端到端 GEO 系统？从 GEO 系统开始。
- 想搞清楚爬虫、robots.txt 与 AI 答案如何选源的原始依据？从官方文档开始。
- 想看同行评审论文或大规模行业研究？从研究与论文开始。

## 目录

- [Agent Skills](#agent-skills)
- [开源工具与代码](#开源工具与代码)
- [GEO 系统](#geo-系统)
- [官方文档](#官方文档)
- [研究与论文](#研究与论文)
  - [基础论文](#基础论文)
  - [基准与数据集](#基准与数据集)
  - [行业研究与文章](#行业研究与文章)
- [商业工具附录](#商业工具附录)

## Agent Skills

可安装进 Claude Code、Codex、Cursor、Gemini CLI 等编码智能体的技能。每个条目都链接到公开仓库，安装方式与兼容的智能体见仓库说明。末尾元信息依次为 Stars、License、最近提交月份与兼容的智能体。

- [China GEO Optimizer](https://github.com/esncy/china-geo-optimizer) - 面向中国 AI 引擎生态的 GEO 技能，针对 Kimi、豆包、DeepSeek、文心一言、通义千问等引擎优化内容。 _★ 16 · MIT · 更新于 2026-04 · OpenClaw_
- [Claude SEO](https://github.com/AgriciDaniel/claude-seo) - Claude Code 的 SEO 审计插件，包含 30 个子技能与 20 个智能体，覆盖技术 SEO、schema、GEO/AEO 与 AI 爬虫可访问性。 _★ 36k · MIT · 更新于 2026-12 · Claude Code / Codex (limited)_
- [EveryInfra SEO Skills](https://github.com/everyinfra/seo-skills) - 面向 Claude Code、Codex 等十个智能体宿主平台的全球 SEO/GEO 技能包，内置 56 个标准库脚本与 18 个市场门户。 _★ 1.7k · Apache-2.0 · 更新于 2026-12 · Claude Code / Codex / Cursor / Gemini CLI / Copilot_
- [Fire Your SEO Agency](https://github.com/leopard627/fire-your-seo-agency) - 一个 Claude Code 技能，自动审计并优化站点的 SEO、AEO、GEO、LLMO 与 Naver NEO。 _★ 1k · MIT · 更新于 2026-12 · Claude Code / Codex_
- [GEO Optimizer Skill](https://github.com/Auriti-Labs/geo-optimizer-skill) - 开源 GEO 引擎，为任意网站给出 0 到 100 的 AI 答案就绪度评分，并返回具体修复建议。 _★ 1.5k · MIT · 更新于 2026-12 · Claude Code / Cursor / Windsurf (MCP)_
- [geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude) - GEO 优先的 Claude Code SEO 技能，可评估内容可引用性、审计 AI 爬虫访问并改写内容以适配 AI 搜索。 _★ 12k · MIT · 更新于 2026-12 · Claude Code_
- [GTM Engineer Skills](https://github.com/onvoyage-ai/gtm-engineer-skills) - 一套智能体工作流，产出 AEO 审计、GEO 提示词聚类、内容架构与代码级站点修复。 _★ 1.4k · MIT · 更新于 2026-10 · Claude Code / Codex_
- [NotFair Plugin](https://github.com/nowork-studio/notfair-plugin) - 面向 Claude Code、Codex、Hermes 等兼容智能体的 SEO、GEO 与营销工作流，覆盖站点审计到流量下滑排查。 _★ 4.4k · MIT · 更新于 2026-12 · Claude Code / Codex / Cursor / Gemini CLI / Hermes_
- [SEO Prompt Master](https://github.com/umutxyp/Seo-Promt-Master) - 零依赖 CLI 加智能体技能，用于技术 SEO 与 GEO 审计，内置 47 条提示词与可溯源的搜索引擎规则知识库。 _★ 609 · MIT · 更新于 2026-12 · Claude Code / Codex / Cursor / Gemini CLI / Copilot_
- [SEO Skills](https://github.com/Illyism/seo-skills) - 32 个开源 SEO/GEO 技能，支持 Claude Code、Cursor、Codex 与 Antigravity，覆盖技术 SEO、Search Console 与 AEO。 _★ 2.6k · MIT · 更新于 2026-12 · Claude Code / Cursor / Codex / Antigravity_
- [Ultimate SEO + GEO](https://github.com/mykpono/ultimate-seo-geo) - 与模型无关的 SEO/GEO 审计智能体，通过 AGENTS.md 适配各类编码工具，并生成可直接部署的修复。 _★ 116 · MIT · 更新于 2026-12 · AGENTS.md-compatible agents_

## 开源工具与代码

可以本地运行或嵌入自有 GEO 管线的库、linter、命令行工具、智能体与 MCP 服务器。末尾元信息依次为 Stars、License、最近提交月份与工具形态。

- [AEO Audit Action](https://github.com/Canonry/aeo-audit-action) - 在持续集成中对站点执行静态 AEO 审计的 GitHub Action。 _★ 1 · MIT · 更新于 2026-12 · GitHub Action_
- [Agent Readiness](https://github.com/Canonry/agent-readiness) - TypeScript 库与 CLI，评估网站对 AI 智能体与爬虫的就绪程度。 _★ 8 · MIT · 更新于 2026-12 · library + CLI_
- [answerlint](https://github.com/rakeshcheekatimala/answerlint) - 受 Lighthouse 启发、为网页内容打 AEO 与 GEO 分数的命令行审计工具。 _★ 8 · MIT · 更新于 2026-10 · CLI_
- [eGEOagents](https://github.com/mverab/eGEOagents) - 开源 GEO 与 AEO 工具集，优化内容以便被生成式答案引擎检索与引用。 _★ 224 · MIT · 更新于 2026-12 · toolkit_
- [geo-lint](https://github.com/IJONIS/geo-lint) - 开源的 GEO linter，内置 92 条 SEO、GEO 与内容质量规则，可由 AI 智能体直接运行、读取并自动修复。 _★ 41 · MIT · 更新于 2026-03 · linter_
- [geo-optimizer](https://github.com/geo-team-red/geo-optimizer) - 可插拔的 Go 语言 GEO 框架，内置常用优化策略与清晰的扩展接口。 _★ 102 · MIT · 更新于 2026-03 · framework (Go)_
- [mcp-geo](https://github.com/AKzar1el/mcp-geo) - DigestSEO 的 MCP 服务器，为 SEO 与 GEO 团队追踪品牌在 AI 搜索平台中的提及与引用。 _★ 67 · MIT · 更新于 2026-12 · MCP server_
- [OpenGSO](https://github.com/sherwinvishesh/OpenGSO) - 命令行工具，为站点评估 AI 可读性、为每个页面生成 Markdown 孪生版本，并在同一 URL 上面向智能体提供。 _★ 369 · Apache-2.0 · 更新于 2026-12 · CLI_

## GEO 系统

可自部署、端到端的平台，用于监测并提升品牌在 AI 回答中的出现、提及与引用。条目按字母顺序排列。末尾元信息依次为 Stars、License、最近提交月份，有公开说明时列出覆盖的 AI 引擎，最后是部署方式。

- [Ansvisor](https://github.com/ansvisor/ansvisor) - 面向 AI 搜索的开源 AI 营销平台，帮助团队在 ChatGPT、Gemini 与 Google AI Overviews 的回答中胜出。 _★ 277 · MIT · 更新于 2026-12 · ChatGPT、Gemini、AI Overviews · 自托管_
- [Aperture](https://github.com/anyin-ai/aperture) - 开源 AI 可见性监测与分析平台，覆盖 ChatGPT、Perplexity 与 Google AI Overviews。 _★ 32 · MIT · 更新于 2026-12 · ChatGPT、Perplexity、AI Overviews · 自托管_
- [Caldrin Search](https://github.com/ankurmans/caldrin-search-oss) - 可自部署的 SEO 与 AI 可见性平台，自带 MCP 服务器，使用自有模型密钥即可运行在 Cloudflare 上。 _★ 860 · AGPL-3.0 · 更新于 2026-12 · 自托管 / Cloudflare_
- [Canonry](https://github.com/Canonry/canonry) - 自部署、智能体优先的 AEO 与 AI SEO 平台，追踪并处理品牌在 AI 回答中的提及与引用。 _★ 233 · MIT · 更新于 2026-12 · 自托管_
- [Elmo](https://github.com/elmohq/elmo) - 可自部署的 AEO 与 GEO 平台，追踪品牌在 ChatGPT、Claude、Perplexity、Gemini 与 Google AI Overviews 中的提及、引用与情感倾向。 _★ 906 · MIT · 更新于 2026-12 · ChatGPT、Claude、Perplexity、Gemini、AI Overviews · 自托管 / 托管云_
- [Gego](https://github.com/AI2HU/gego) - 跨多个大语言模型监测品牌 GEO 表现的追踪系统。 _★ 113 · GPL-3.0 · 更新于 2026-07 · LLMs · 自托管_
- [GEO/AEO Tracker](https://github.com/danishashko/geo-aeo-tracker) - 本地优先的提示词追踪器，覆盖 ChatGPT、Gemini 与 Google AI Mode，按国家监测品牌提及、引用与竞品。 _★ 352 · MIT · 更新于 2026-12 · ChatGPT、Gemini、AI Mode · 本地优先_
- [GEOFlow](https://github.com/yaojingang/GEOFlow) - 开源 GEO 内容工程与多站点分发平台，带 AI 质量检查。 _★ 4.3k · AGPL-3.0 · 更新于 2026-12 · 自托管_
- [GEOLook](https://github.com/aigclink/geolook) - 开源端到端 GEO 落地系统，覆盖现状分析、诊断、策略、工单、执行与验证。 _★ 853 · MIT · 更新于 2026-08 · 自托管_
- [GEORank](https://github.com/yaojingang/GEORank) - 开源 GEO 排名与优化平台，追踪并提升品牌在生成式引擎中的可见性。 _★ 565 · Apache-2.0 · 更新于 2026-11 · 自托管_
- [Limelit Open](https://github.com/limelit-co/open) - 自托管的 AI 可见性追踪平台，覆盖 ChatGPT、Claude、Perplexity、Gemini 与 Google AI Overviews 的 AEO、GEO 与 LLMO。 _★ 431 · Apache-2.0 · 更新于 2026-11 · ChatGPT、Claude、Perplexity、Gemini、AI Overviews · 自托管_
- [Marmalade](https://github.com/AlexjComeau/marmalade) - Profound、Peec AI 与 Jam 的开源替代方案，找出生成式引擎引用了哪些品牌与页面。 _★ 199 · MIT · 更新于 2026-12 · 自托管_
- [Oneglanse](https://github.com/oneglanse/oneglanse) - 开源 AI 可见性、AEO 与 GEO 追踪器，覆盖 ChatGPT、Perplexity、Gemini、Claude 与 Google AI Overviews。 _★ 281 · MIT · 更新于 2026-11 · ChatGPT、Perplexity、Gemini、Claude、AI Overviews · 自托管_

## 官方文档

来自搜索引擎与 AI 平台的第一方文档，涵盖抓取、索引、robots.txt 控制以及在生成式回答中的呈现。本章节只收录官方厂商域名。末尾元信息列出发布方、文档类型与本列表最后一次核验页面的月份。

- [Anthropic Crawlers](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) - 解释 ClaudeBot、Claude-SearchBot 与 Claude-User 三种机器人、它们如何对待 robots.txt，以及站长如何屏蔽它们。 _Anthropic · 爬虫参考 · 核验于 2026-12_
- [Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/webmasters-guidelines-30fba23a) - 微软官方指南，说明如何在 Bing 搜索中被更好地抓取、索引与排名。 _Microsoft · 优化指南 · 核验于 2026-12_
- [Cloudflare AI Crawl Control](https://developers.cloudflare.com/ai-crawl-control/) - 在 Cloudflare 边缘节点观测、控制与管理 AI 爬虫访问的官方文档。 _Cloudflare · 厂商文档 · 核验于 2026-12_
- [Google Crawler Overview](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers) - Google 爬虫与抓取器总览，包括 user-agent 标识、验证方法与技术属性。 _Google · 爬虫参考 · 核验于 2026-12_
- [Google Search AI Features Guide](https://developers.google.com/search/docs/appearance/ai-features) - 针对 AI Overviews 与 AI Mode 的官方优化指南，并包含对 AEO/GEO 常见说法的辟谣章节。 _Google · 优化指南 · 核验于 2026-12_
- [Google-Extended Token](https://developers.google.com/crawling/docs/google-extended) - 解释 Google-Extended 这个 robots.txt 产品令牌，它控制内容是否用于 Gemini 训练及非 Search 的 grounding。 _Google · robots 令牌 · 核验于 2026-12_
- [IndexNow](https://www.indexnow.org/documentation) - 开放协议文档，站点可借此把变更的 URL 即时提交给 Bing、Yandex 等参与的搜索引擎。 _IndexNow · 协议文档 · 核验于 2026-12_
- [llms.txt](https://llmstxt.org/) - llms.txt Markdown 文件规范，帮助大语言模型找到并使用网站的核心内容。 _llmstxt.org · 社区规范 · 核验于 2026-12_
- [OpenAI Crawlers Overview](https://developers.openai.com/api/docs/bots) - GPTBot、OAI-SearchBot、ChatGPT-User 的官方总览，包括 robots.txt 控制项与公开 IP 段。 _OpenAI · 爬虫参考 · 核验于 2026-12_
- [Perplexity Crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) - PerplexityBot 与 Perplexity-User 的官方文档，包括 robots.txt 设置、IP 段与 WAF 配置指引。 _Perplexity · 爬虫参考 · 核验于 2026-12_
- [RFC 9309: Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309.html) - IETF 标准，定义爬虫如何解析并遵守 robots.txt 排除协议。 _IETF · 标准 · 核验于 2026-12_

## 研究与论文

关于生成式引擎优化、引用行为与排名操纵的同行评审论文、预印本、基准测试与行业研究。

### 基础论文

- [Adversarial Search Engine Optimization for Large Language Models](https://arxiv.org/abs/2406.18382) - 提出偏好操纵攻击：精心构造的网站内容可以诱使 LLM 推广攻击者的产品并贬低竞争对手。 _被引 110（OpenAlex，2026-12） · arXiv preprint · 预印本 · arXiv:2406.18382_
- [GEO: Generative Engine Optimization](https://arxiv.org/abs/2311.09735) - KDD 2024 论文，正式提出生成式引擎优化框架，并评估九种内容优化策略在生成式回答中的可见性效果。 _被引 403（OpenAlex，2026-12） · KDD 2024 · 同行评审 · arXiv:2311.09735_
- [Manipulating Large Language Models to Increase Product Visibility](https://arxiv.org/abs/2404.07981) - 证明在商品页面加入策略性文本序列能显著提高其成为 LLM 首选推荐的概率。 _被引 107（OpenAlex，2026-12） · arXiv preprint · 预印本 · arXiv:2404.07981_
- [Ranking Manipulation for Conversational Search Engines](https://arxiv.org/abs/2406.03589) - EMNLP 2024 研究，考察提示注入如何改变对话式搜索回答中来源的排名与引用顺序。 _被引 67（OpenAlex，2026-12） · EMNLP 2024 · 同行评审 · arXiv:2406.03589_

### 基准与数据集

- [C-SEO Bench](https://arxiv.org/abs/2506.11097) - NeurIPS 2025 Datasets and Benchmarks 论文，跨任务、跨领域并在竞争性采用设定下测试对话式 SEO 方法。 _被引 42（OpenAlex，2026-12） · NeurIPS D&B 2025 · 同行评审 · arXiv:2506.11097_
- [Counter-GEO-Bench](https://arxiv.org/abs/2609.02316) - EMNLP 2026 基准，使用 247 条经人工校验、质量门槛过滤的查询评估针对信息扭曲型 GEO 重写的防御手段。 _被引 2（OpenAlex，2026-12） · EMNLP 2026 · 同行评审 · arXiv:2609.02316_
- [GEO-Bench](https://arxiv.org/abs/2605.29107) - 统一基准，在同一协议下比较黑盒、白盒与白帽 GEO 排名操纵方法。 _被引 11（OpenAlex，2026-12） · arXiv preprint · 预印本 · arXiv:2605.29107_

### 行业研究与文章

- [Ahrefs AI Traffic Research](https://ahrefs.com/blog/ai-traffic-research/) - 基于约 35,000 个网站的分析，发现 AI 引荐流量占比很小，并揭示 AI 流量随站点规模与行业变化的差异。 _2025-03 · 厂商研究 · 方法论公开 · ~35,000 websites_
- [AirOps State of AI Search 2026](https://www.airops.com/research/the-2026-state-of-ai-search) - 基于 ChatGPT、Gemini、Perplexity 与 Google AI Mode 数百万数据点的报告，分析时效性、结构化与站外信号如何驱动引用。 _2025-12 · 厂商研究 · 方法论部分公开 · millions of datapoints_
- [Conductor 2026 AEO/GEO Benchmarks Report](https://www.conductor.com/academy/aeo-geo-benchmarks-report/) - 覆盖 13,770 个企业域名、33 亿次会话与 1,700 万条 AI 回答的分析，公开了方法论与行业拆分。 _2025-11 · 厂商研究 · 方法论公开 · 13,770 domains, 3.3B sessions, 17M AI responses_
- [Minuttia State of AEO Report 2026](https://minuttia.com/state-of-aeo) - 对 599 名 SEO、内容与增长从业者的调查，涵盖 AEO 采用情况、预算、衡量实践与挑战。 _2026-06 · 独立研究 · 方法论公开 · 599 respondents_
- [State of AI Search Optimization 2026](https://www.searchenginejournal.com/state-of-ai-search-optimization-2026/564367/) - Kevin Indig 的指南，拆解决定 LLM 是否呈现并引用一个品牌的检索、引用与信任因素。 _2026-01 · 独立研究 · 方法论部分公开_

## 商业工具附录

**Commercial · Not audited（商业产品 · 未经审核）。** 以下平台均为商业产品，仅供索引参考。条目按字母顺序排列，本列表不对其进行评估或背书，也不接受付费排位。末尾元信息列出产品类别、公开起始价（或需联系销售），以及有公开说明时的引擎覆盖数量。

- [Ahrefs Brand Radar](https://ahrefs.com/brand-radar) - 追踪品牌在 AI Overviews、AI Mode、ChatGPT、Gemini、Perplexity 与 Claude 中的提及、引用与声量份额。 _AI 可见性追踪 · $50/mo 起 · 覆盖 6 个引擎_
- [AthenaHQ](https://athenahq.ai/) - 面向商业与企业客户的 AEO 与 GEO 平台，将 AI 搜索可见性追踪与智能体结合。 _AEO/GEO 平台 · $295/mo 起 · 覆盖 11+ 个模型_
- [Authoritas](https://www.authoritas.com/) - 在经典排名追踪之外增加 AI 搜索可见性追踪的 SEO 平台。 _SEO + AI 可见性 · 需联系销售_
- [Botify](https://www.botify.com/) - 聚焦大型站点抓取、索引与技术性能的 AI 搜索优化平台。 _AI 搜索优化 · 需联系销售_
- [Conductor](https://www.conductor.com/) - 企业级 AEO 与 SEO 平台，提供 AI 搜索可见性、内容生成、7×24 站点监控与开箱即用的智能体。 _AEO/GEO 平台 · 需联系销售_
- [Evertune](https://www.evertune.ai/) - AI 品牌监测平台，追踪模型在客户旅程各阶段如何描述品牌。 _AI 品牌监测 · 需联系销售 · 覆盖 11 个模型_
- [Geoptie](https://geoptie.com/) - AI 可见性平台，展示 ChatGPT、Gemini、Claude、Perplexity 与 Google AI 如何回答买家问题、引用哪些来源以及该修什么。 _AI 可见性平台 · $49/mo 起_
- [Knowatoa](https://knowatoa.com/) - 面向代理商的 AI 可见性工具，用一个套餐追踪 ChatGPT、AI Overviews、Claude 与 Gemini 对每个客户的表述。 _AI 可见性平台 · $99/mo 起_
- [Peec AI](https://peec.ai/) - 面向营销团队的 AI 搜索平台，追踪品牌在 AI 回答中如何被发现、呈现与推荐。 _AI 可见性追踪 · $95/mo 起 · 覆盖 20+ 个模型_
- [Profound](https://www.tryprofound.com/) - AI 营销平台，展示客户向 AI 提问什么、派智能体据此行动并衡量结果。 _AI 营销平台 · 需联系销售_
- [Rankscale](https://rankscale.ai/) - 面向代理商与企业团队的 AI 可见性平台，在 17 个以上 AI 引擎中监测并提升品牌呈现。 _AI 可见性平台 · $99/mo 起 · 覆盖 17+ 个引擎_

## 贡献

欢迎贡献。收录标准、条目格式、元信息字段与评审流程见 [contributing.md](contributing.md)，随后可提交 pull request 或 issue。请编辑 `data/resources.json`，并用 `uv run python scripts/geo_stack.py render` 重新生成 README；提交前在本地运行 `pnpm install && pnpm lint`。

在法律允许的最大范围内，作者已依据 [CC0 1.0](LICENSE) 放弃对本列表内容的全部著作权及相关权利。示例代码采用 [MIT 许可](LICENSE-CODE)。
