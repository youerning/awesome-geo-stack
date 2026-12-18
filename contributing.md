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

## Entry format

Use the following format in `README.md` (and mirror the entry in `README.zh-CN.md`):

```markdown
- [Name](https://example.com) - Short description ending with a period.
```

Formatting rules:

- One entry per line, bullets using `-`, alphabetical within each section or subsection.
- The description must be a single sentence or two, start with a capital letter, and end with a period.
- Do not start the description with the item name.
- Keep the link text stable and descriptive. Prefer the project name over a domain name.
- Link directly to the canonical project, repository, or documentation page, without trailing slashes or UTM parameters.
- Entries must be added to both `README.md` and `README.zh-CN.md`, unless you are only fixing a typo.
- Do not open a pull request that only changes wording or ordering of existing entries without a substantive reason.

## Review and maintenance

- Maintainers run `pnpm install && pnpm lint` before merging. The linter is `awesome-lint`.
- Every entry is expected to be re-verified quarterly. Dead links and abandoned projects are removed or marked stale.
- Add the date of link verification and the source of the finding in the pull request description.
- Be civil and follow the [Code of Conduct](code-of-conduct.md).

## License

By contributing, you agree that your contributions to the list content are released under CC0 1.0, and that code samples you add are released under the MIT license.
