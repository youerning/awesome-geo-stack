# Awesome GEO Stack

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated stack of agent skills, open-source tools, code, and official docs for Generative Engine Optimization (GEO) and AI search visibility.

English | [简体中文](README.zh-CN.md)

Generative Engine Optimization (GEO) is the practice of making content discoverable, retrievable, and citable in AI-generated answers from ChatGPT, Google AI Overviews, Google AI Mode, Perplexity, Gemini, Claude, Copilot, and other generative search engines. This list is organized around three principles:

- Skills first: installable agent skills lead the list, because they turn GEO advice into repeatable workflows inside coding agents.
- Open source first: tools, code, and systems in the main sections are open source; commercial platforms live in a clearly labeled appendix.
- Official docs first: the documentation section links only to first-party sources from search engines and AI platforms.

Pick a reading path:

- Want to install a GEO skill into Claude Code, Codex, Cursor, or another coding agent? Start with Agent Skills.
- Want libraries, linters, command-line tools, or an MCP server to build with? Start with Open-Source Tools & Code.
- Want to self-host an AI visibility tracker or an end-to-end GEO system? Start with GEO Systems.
- Want the ground truth on crawlers, robots.txt, and how AI answers select sources? Start with Official Docs.
- Want peer-reviewed evidence or large industry studies? Start with Research & Papers.

## Contents

- [Agent Skills](#agent-skills)
- [Open-Source Tools & Code](#open-source-tools--code)
- [GEO Systems](#geo-systems)
- [Official Docs](#official-docs)
- [Research & Papers](#research--papers)
  - [Foundational Papers](#foundational-papers)
  - [Benchmarks & Datasets](#benchmarks--datasets)
  - [Industry Studies & Articles](#industry-studies--articles)
- [Commercial Tools](#commercial-tools)

## Agent Skills

Installable skills for coding agents such as Claude Code, Codex, Cursor, and Gemini CLI. Each entry links to a public repository with its own install instructions and supported agents.

- [China GEO Optimizer](https://github.com/esncy/china-geo-optimizer) - Chinese-language GEO skill that adapts content for Kimi, Doubao, DeepSeek, Wenxin, Tongyi Qianwen, and other Chinese AI engines.
- [Claude SEO](https://github.com/AgriciDaniel/claude-seo) - SEO audit plugin for Claude Code with 30 sub-skills and 20 agents covering technical SEO, schema, GEO/AEO, and AI crawler readiness.
- [EveryInfra SEO Skills](https://github.com/everyinfra/seo-skills) - Global SEO and GEO skill pack for Claude Code, Codex, and ten agent hosts, with 56 standard-library scripts and 18 market portals.
- [Fire Your SEO Agency](https://github.com/leopard627/fire-your-seo-agency) - Claude Code skill that audits and optimizes sites for SEO, AEO, GEO, LLMO, and Naver NEO.
- [GEO Optimizer Skill](https://github.com/Auriti-Labs/geo-optimizer-skill) - Open-source GEO engine that scores any site from 0 to 100 for AI answer readiness and returns concrete fixes.
- [geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude) - GEO-first SEO skill for Claude Code that scores citability, audits AI crawler access, and rewrites content for AI search.
- [GTM Engineer Skills](https://github.com/onvoyage-ai/gtm-engineer-skills) - Agent workflows that produce AEO audits, GEO prompt clusters, content architecture, and code-level website fixes.
- [NotFair Plugin](https://github.com/nowork-studio/notfair-plugin) - SEO, GEO, and marketing workflows for Claude Code, Codex, Hermes, and other compatible agents, from site audits to traffic-drop investigations.
- [SEO Prompt Master](https://github.com/umutxyp/Seo-Promt-Master) - Zero-dependency CLI plus agent skill for technical SEO and GEO audits, with 47 prompts and a cited knowledge base of search engine rules.
- [SEO Skills](https://github.com/Illyism/seo-skills) - Thirty-two open-source SEO and GEO skills for Claude Code, Cursor, Codex, and Antigravity, covering technical SEO, Search Console, and AEO.
- [Ultimate SEO + GEO](https://github.com/mykpono/ultimate-seo-geo) - LLM-agnostic SEO and GEO audit agent that works through AGENTS.md on any coding tool and generates deployable fixes.

## Open-Source Tools & Code

Libraries, linters, command-line tools, agents, and an MCP server that you can run locally or embed in your own GEO pipeline.

- [AEO Audit Action](https://github.com/Canonry/aeo-audit-action) - GitHub Action that runs a static AEO audit on a site in continuous integration.
- [Agent Readiness](https://github.com/Canonry/agent-readiness) - TypeScript library and CLI that scores how ready a website is for AI agents and crawlers.
- [answerlint](https://github.com/rakeshcheekatimala/answerlint) - CLI that audits web content for AEO and GEO scores, inspired by Lighthouse.
- [eGEOagents](https://github.com/mverab/eGEOagents) - Open-source GEO and AEO toolkit that optimizes content to be retrieved and cited by generative answer engines.
- [geo-lint](https://github.com/IJONIS/geo-lint) - GEO linter with 92 rules for SEO, GEO, and content quality that AI agents can run, read, and fix.
- [geo-optimizer](https://github.com/geo-team-red/geo-optimizer) - Pluggable Go framework for generative engine optimization with built-in strategies and a clean extension interface.
- [mcp-geo](https://github.com/AKzar1el/mcp-geo) - DigestSEO MCP server that tracks brand mentions and citations across AI search platforms for SEO and GEO teams.
- [OpenGSO](https://github.com/sherwinvishesh/OpenGSO) - Command-line tool that scores a site for AI readability, writes a Markdown twin of every page, and serves it to agents at the same URL.

## GEO Systems

End-to-end, self-hostable platforms for monitoring and improving how brands appear, get mentioned, and get cited in AI answers. Entries are alphabetical.

- [Ansvisor](https://github.com/ansvisor/ansvisor) - Open-source AI marketing platform for AI search that helps teams win answers on ChatGPT, Gemini, and Google AI Overviews.
- [Aperture](https://github.com/anyin-ai/aperture) - Open-source AI visibility monitoring and analytics across ChatGPT, Perplexity, and Google AI Overviews.
- [Caldrin Search](https://github.com/ankurmans/caldrin-search-oss) - Self-hostable SEO and AI visibility platform with an MCP server that runs on Cloudflare with your own provider keys.
- [Canonry](https://github.com/Canonry/canonry) - Self-hosted, agent-first AEO and AI SEO platform that tracks and acts on brand mentions and citations across AI answers.
- [Elmo](https://github.com/elmohq/elmo) - Self-hostable AEO and GEO platform that tracks brand mentions, citations, and sentiment across ChatGPT, Claude, Perplexity, Gemini, and Google AI Overviews.
- [Gego](https://github.com/AI2HU/gego) - Generative Engine Optimization tracker for monitoring a brand across large language models.
- [GEO/AEO Tracker](https://github.com/danishashko/geo-aeo-tracker) - Local-first prompt tracker for ChatGPT, Gemini, and Google AI Mode that monitors brand mentions, citations, and competitors by country.
- [GEOFlow](https://github.com/yaojingang/GEOFlow) - Open-source content engineering and multi-site distribution platform for GEO workflows, with AI quality inspection.
- [GEOLook](https://github.com/aigclink/geolook) - Open-source end-to-end GEO implementation covering analysis, diagnosis, strategy, tickets, execution, and verification.
- [GEORank](https://github.com/yaojingang/GEORank) - Open-source GEO ranking and optimization platform for tracking and improving brand visibility in generative engines.
- [Limelit Open](https://github.com/limelit-co/open) - Self-hosted AI visibility tracking for AEO, GEO, and LLMO across ChatGPT, Claude, Perplexity, Gemini, and Google AI Overviews.
- [Marmalade](https://github.com/AlexjComeau/marmalade) - Open-source alternative to Profound, Peec AI, and Jam that finds which brands and pages generative engines cite.
- [Oneglanse](https://github.com/oneglanse/oneglanse) - Open-source AI visibility, AEO, and GEO tracker for ChatGPT, Perplexity, Gemini, Claude, and Google AI Overviews.

## Official Docs

First-party documentation from search engines and AI platforms on crawling, indexing, robots.txt controls, and appearance in generative answers. Only official vendor domains are listed here.

- [Anthropic Crawlers](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) - Explains ClaudeBot, Claude-SearchBot, and Claude-User, how Anthropic bots treat robots.txt, and how site owners can block them.
- [Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/webmasters-guidelines-30fba23a) - Official guidelines from Microsoft for crawling, indexing, and ranking well in Bing Search.
- [Cloudflare AI Crawl Control](https://developers.cloudflare.com/ai-crawl-control/) - Documentation for observing, controlling, and managing how AI crawlers access sites at Cloudflare's edge.
- [Google Crawler Overview](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers) - Overview of Google's crawlers and fetchers, including user-agent tokens, verification methods, and technical properties.
- [Google Search AI Features Guide](https://developers.google.com/search/docs/appearance/ai-features) - Official guidance for optimizing websites for AI Overviews and AI Mode, including a mythbusting section on AEO and GEO claims.
- [Google-Extended Token](https://developers.google.com/crawling/docs/google-extended) - Explains the Google-Extended robots.txt product token that controls use of content for Gemini training and non-Search grounding.
- [IndexNow](https://www.indexnow.org/documentation) - Documentation for the open protocol that lets sites instantly submit changed URLs to participating search engines such as Bing and Yandex.
- [llms.txt](https://llmstxt.org/) - Specification for the llms.txt Markdown file that helps large language models find and use a website's key content.
- [OpenAI Crawlers Overview](https://developers.openai.com/api/docs/bots) - Official overview of GPTBot, OAI-SearchBot, ChatGPT-User, and their robots.txt controls and published IP ranges.
- [Perplexity Crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) - Official documentation for PerplexityBot and Perplexity-User, including robots.txt settings, IP ranges, and WAF configuration guidance.
- [RFC 9309: Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309.html) - IETF standard that defines how the robots.txt exclusion protocol is parsed and respected by crawlers.

## Research & Papers

Peer-reviewed papers, preprints, benchmarks, and industry studies on generative engine optimization, citation behavior, and ranking manipulation.

### Foundational Papers

- [Adversarial Search Engine Optimization for Large Language Models](https://arxiv.org/abs/2406.18382) - Introduces preference manipulation attacks that use crafted website content to make LLMs promote attacker products and discredit competitors.
- [GEO: Generative Engine Optimization](https://arxiv.org/abs/2311.09735) - KDD 2024 paper that formalizes generative engine optimization and evaluates nine content-optimization tactics for visibility in generative answers.
- [Manipulating Large Language Models to Increase Product Visibility](https://arxiv.org/abs/2404.07981) - Shows that adding a strategic text sequence to a product page can significantly raise its chance of being the top LLM recommendation.
- [Ranking Manipulation for Conversational Search Engines](https://arxiv.org/abs/2406.03589) - EMNLP 2024 study of prompt injections that alter the ranking and citation order of sources in conversational search answers.

### Benchmarks & Datasets

- [C-SEO Bench](https://arxiv.org/abs/2506.11097) - NeurIPS 2025 Datasets and Benchmarks paper that tests conversational SEO methods across tasks, domains, and competitive adoption settings.
- [Counter-GEO-Bench](https://arxiv.org/abs/2609.02316) - EMNLP 2026 benchmark that evaluates defenses against information-distorting GEO rewrites using 247 quality-gated queries.
- [GEO-Bench](https://arxiv.org/abs/2605.29107) - Unified benchmark that compares black-box, white-box, and white-hat GEO ranking-manipulation methods under one protocol.

### Industry Studies & Articles

- [Ahrefs AI Traffic Research](https://ahrefs.com/blog/ai-traffic-research/) - Analysis of roughly 35,000 websites showing that AI referrals are a small share of traffic and how AI traffic differs by site size and industry.
- [AirOps State of AI Search 2026](https://www.airops.com/research/the-2026-state-of-ai-search) - Report drawn from millions of datapoints across ChatGPT, Gemini, Perplexity, and Google AI Mode on the freshness, structure, and off-site signals that drive citations.
- [Conductor 2026 AEO/GEO Benchmarks Report](https://www.conductor.com/academy/aeo-geo-benchmarks-report/) - Analysis of 13,770 enterprise domains, 3.3 billion sessions, and 17 million AI responses, with a published methodology and industry breakdowns.
- [Minuttia State of AEO Report 2026](https://minuttia.com/state-of-aeo) - Survey of 599 SEO, content, and growth professionals on AEO adoption, budgets, measurement practices, and challenges.
- [State of AI Search Optimization 2026](https://www.searchenginejournal.com/state-of-ai-search-optimization-2026/564367/) - Kevin Indig's guide to the retrieval, citation, and trust factors that determine whether LLMs surface and cite a brand.

## Commercial Tools

**Commercial · Not audited.** The platforms below are commercial products listed for reference only. Entries are alphabetical, are not evaluated or endorsed by this list, and cannot pay for placement.

- [Ahrefs Brand Radar](https://ahrefs.com/brand-radar) - Tracks brand mentions, citations, and share of voice across AI Overviews, AI Mode, ChatGPT, Gemini, Perplexity, and Claude.
- [AthenaHQ](https://athenahq.ai/) - AEO and GEO platform for commercial and enterprise businesses, combining AI search visibility tracking with agents.
- [Authoritas](https://www.authoritas.com/) - SEO platform that adds AI search visibility tracking alongside classic rank tracking.
- [Botify](https://www.botify.com/) - AI search optimization platform focused on large-site crawling, indexing, and technical performance.
- [Conductor](https://www.conductor.com/) - Enterprise AEO and SEO platform with AI search visibility, content generation, website monitoring, and turnkey agents.
- [Evertune](https://www.evertune.ai/) - AI brand monitoring platform that tracks how models represent a brand across the customer journey.
- [Geoptie](https://geoptie.com/) - AI visibility platform that shows how ChatGPT, Gemini, Claude, Perplexity, and Google AI answer buyer questions, which sources they cite, and what to fix.
- [Knowatoa](https://knowatoa.com/) - AI visibility tool for agencies that tracks what ChatGPT, AI Overviews, Claude, and Gemini say about every client under one plan.
- [Peec AI](https://peec.ai/) - AI search platform for marketing teams that tracks how brands are discovered, represented, and recommended in AI answers.
- [Profound](https://www.tryprofound.com/) - AI marketing platform that shows what customers ask AI, deploys agents to act on it, and measures the results.
- [Rankscale](https://rankscale.ai/) - AI visibility platform for agencies and enterprise teams that monitors and improves brand appearances across more than 17 AI engines.

## Contributing

Contributions are welcome. Read [contributing.md](contributing.md) for the inclusion criteria, entry format, and review process, then open a pull request or an issue. Run `pnpm install && pnpm lint` locally before submitting.

To the extent possible under law, the authors have waived all copyright and related or neighboring rights to this list under [CC0 1.0](LICENSE). Code samples are available under the [MIT license](LICENSE-CODE).
