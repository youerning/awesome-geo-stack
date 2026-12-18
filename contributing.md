# Contributing to Awesome GEO Stack

Thanks for helping improve this list. Pull requests and issues are welcome.

## Scope

Awesome GEO Stack collects resources for Generative Engine Optimization (GEO), Answer Engine Optimization (AEO), and AI search visibility. The list is organized around three principles:

- Skills first: installable agent skills for coding agents are the lead section.
- Open source first: the main sections only accept open-source or official free resources. Commercial SaaS products belong in the Commercial Tools appendix.
- Official docs first: the documentation section only accepts first-party sources from search engines and AI platforms.

Please keep content focused on GEO and AI search visibility. Generic SEO-only resources, marketing agencies, courses, newsletters, podcasts, and video channels are out of scope.

## Inclusion criteria

Every submission must have a canonical, publicly accessible URL, must not contain tracking parameters or affiliate links, and must be useful to a technical audience. Resources must be current: anything unmaintained for more than 12 months may be marked stale or removed.

### Agent Skills

- Public repository with an open-source license.
- Clear installation instructions (command-line or plugin install) in the repository.
- Names the coding agents it is compatible with, such as Claude Code, Codex, Cursor, or Gemini CLI.
- Prompt-only screenshots, paid prompt packs, and closed-source skills are not accepted.

### Open-Source Tools & Code

- Public repository with an open-source license.
- README explains installation and usage.
- Actively maintained, with commits within the last 12 months.

### GEO Systems

- Self-hostable (Docker, Compose, source, or similar) or offers a publicly verifiable demo.
- Closed-source commercial platforms belong in the Commercial Tools appendix instead.

### Official Docs

- First-party official documentation from a search engine or AI platform, such as OpenAI, Google Search Central, Anthropic, Perplexity, Microsoft/Bing, or Cloudflare.
- Specifications and standards from their official standards body (for example, the IETF RFC Editor) are also accepted.
- Third-party explainers, agency blog posts, and SEO tool guides are not accepted.

### Research & Papers

- Papers: public link (arXiv, DOI, or conference page), explicit method or experiment, and preferably peer-reviewed; top-tier venue status is not required.
- Industry studies and articles: published in 2024 or later, with a published methodology and data definitions. Vendor research is acceptable when its sample and method are disclosed.
- Marketing fluff, SEO listicles, tutorials, newsletters, podcasts, and videos are not accepted.

### Commercial Tools

- Commercial products belong in the Commercial Tools appendix only.
- Entries are alphabetical and labeled `Commercial · Not audited`. Being listed is not an endorsement or an audit.
- Paid placement, affiliate deals, and ranked spots are not accepted.

### Maintainer projects

Projects maintained by the repository owner are generally not included during the early growth of this list. If they are ever added, they must be labeled `by repo author`, kept in alphabetical order, and never pinned.

## Metadata annotated on each entry

Every entry ends with a compact italic snapshot. All snapshot values are refreshed monthly by GitHub Actions; the current snapshot month is also stated in each README.

| Section | Annotated fields | Source |
| --- | --- | --- |
| Agent Skills | `★` GitHub stars, license, last push month, compatible agents | GitHub API (auto), agents (curated) |
| Open-Source Tools & Code | `★` GitHub stars, license, last push month, tool form | GitHub API (auto), form (curated) |
| GEO Systems | `★` GitHub stars, license, last push month, covered AI engines when documented, deployment model | GitHub API (auto), engines and deploy (curated) |
| Official Docs | Publisher, document type, month this list last checked the page | Curated |
| Research & Papers | Citation count with source and month, venue and year, peer-review status, arXiv ID | OpenAlex API (citations), curated (venue and status) |
| Industry Studies & Articles | Publication month, vendor or independent research, methodology openness, sample size | Curated |
| Commercial Tools | Product category, published starting price or pricing on request, stated engine coverage when available | Curated from the vendor site |

Field definitions and refresh behavior:

- Stars are shown as a snapshot at the snapshot month, rounded (`★ 906`, `★ 4.4k`, `★ 36k`); they are not live counts. The `★` marker is followed by the SPDX license identifier and either `pushed YYYY-MM`, `stale · pushed YYYY-MM` (no push for more than 12 months), or `archived`.
- Citation counts come from OpenAlex, which aggregates Crossref, arXiv, and other sources, and are shown with the source and snapshot month. OpenAlex counts can differ from Google Scholar or Semantic Scholar counts; this list standardizes on OpenAlex and does not mix sources.
- Official Docs `checked` is the month this list last verified the page. It is not necessarily the vendor's own last-updated date.
- Starting prices are the lowest publicly listed plan on the vendor site at curation time and are only a snapshot; verify on the vendor site before buying. `pricing on request` means no public price was listed.
- Engine coverage is shown only when the vendor publicly states a number or a list; otherwise it is omitted.
- Auto-generated fields (`repo.*` and `metrics.citations` in `data/resources.json`) must not be edited by hand. Curated fields (`meta.*`, names, URLs, and descriptions) are maintained in pull requests.

## Entry format and data files

The list is generated from a single source of truth:

- `data/resources.json` holds every entry: id, name, URL, English and Chinese descriptions, curated `meta.*` fields, and the auto-refreshed `repo.*` and `metrics.citations` snapshots.
- `templates/README.md.j2` and `templates/README.zh-CN.md.j2` hold the README prose and section layout.
- `scripts/geo_stack.py` renders the README files from those sources and refreshes the snapshot metadata.
- `README.md` and `README.zh-CN.md` are generated files. Do not edit them by hand.

To add or change an entry:

1. Edit `data/resources.json` and provide both `description.en` and `description.zh`. Keep entries alphabetical within each section or subsection.
2. Run `uv sync` once, then `uv run python scripts/geo_stack.py render` to regenerate both README files.
3. For a new GitHub-backed entry (skills, tools, or systems), leave the numeric `repo.*` snapshot fields out or run `uv run python scripts/geo_stack.py refresh` locally to populate the latest stars, license, and push month. New papers get their citation snapshot the same way.
4. Run `uv run pytest -q` and `pnpm install && pnpm lint`, then commit `data/resources.json` together with the regenerated README files.

Formatting rules for descriptions:

- One entry per line in the rendered README, bullets using `-`, alphabetical within each section or subsection.
- The description must be a single sentence or two, start with a capital letter, and end with a period.
- Do not start the description with the item name.
- Keep the link text stable and descriptive. Prefer the project name over a domain name.
- Link directly to the canonical project, repository, or documentation page, without trailing slashes or UTM parameters.
- Entries must be added to both languages in `data/resources.json`; a pull request that only updates one language will be sent back.
- Do not open a pull request that only changes wording or ordering of existing entries without a substantive reason.

## Review and maintenance

- Maintainers run `uv run pytest -q`, `uv run python scripts/geo_stack.py render --check`, and `pnpm install && pnpm lint` before merging. CI runs the same checks.
- The `Refresh metadata` GitHub Actions workflow runs on the first day of each month (and on manual dispatch): it refreshes GitHub stars, licenses, last push dates, archived flags, and OpenAlex citation counts, updates `data/resources.json`, regenerates both READMEs, lints them, and commits the result.
- Every entry is expected to be re-verified quarterly for curated fields. Dead links and abandoned projects are removed or marked stale. Update `checked` on Official Docs entries when you verify them.
- Add the date of link verification and the source of the finding in the pull request description.
- Be civil and follow the [Code of Conduct](code-of-conduct.md).

## License

By contributing, you agree that your contributions to the list content are released under CC0 1.0, and that code samples you add are released under the MIT license.
