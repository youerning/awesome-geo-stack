#!/usr/bin/env python3
"""Render README files and refresh snapshot metadata for Awesome GEO Stack.

Usage:
    uv run python scripts/geo_stack.py render
    uv run python scripts/geo_stack.py render --check
    uv run python scripts/geo_stack.py refresh
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any, Callable

from jinja2 import Environment, FileSystemLoader, StrictUndefined

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "resources.json"
TEMPLATES_DIR = ROOT / "templates"
README_TEMPLATES = {
    "README.md": "README.md.j2",
    "README.zh-CN.md": "README.zh-CN.md.j2",
}
STALE_AFTER_DAYS = 365

Fetcher = Callable[..., Any]

DOC_TYPE_LABELS = {
    "guide": ("guide", "优化指南"),
    "crawler_reference": ("crawler reference", "爬虫参考"),
    "robots_token": ("robots token", "robots 令牌"),
    "protocol_spec": ("protocol spec", "协议文档"),
    "vendor_docs": ("vendor docs", "厂商文档"),
    "community_spec": ("community spec", "社区规范"),
    "standard": ("standard", "标准"),
}

METHODOLOGY_LABELS = {
    "public": ("public", "公开"),
    "partial": ("partial", "部分公开"),
    "private": ("private", "未公开"),
}

AFFILIATION_LABELS = {
    "vendor": ("vendor research", "厂商研究"),
    "independent": ("independent research", "独立研究"),
}

DEPLOY_LABELS = {
    "self_hosted": ("self-hosted", "自托管"),
    "managed_cloud": ("managed cloud", "托管云"),
    "local_first": ("local-first", "本地优先"),
    "cloudflare": ("Cloudflare", "Cloudflare"),
}

CATEGORY_LABELS = {
    "tracking": ("AI visibility tracking", "AI 可见性追踪"),
    "aeo_geo": ("AEO/GEO platform", "AEO/GEO 平台"),
    "seo_ai_visibility": ("SEO + AI visibility", "SEO + AI 可见性"),
    "ai_search_optimization": ("AI search optimization", "AI 搜索优化"),
    "brand_monitoring": ("AI brand monitoring", "AI 品牌监测"),
    "ai_visibility": ("AI visibility platform", "AI 可见性平台"),
    "ai_marketing": ("AI marketing platform", "AI 营销平台"),
}


def load_data(path: Path = DATA_PATH) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def save_data(data: dict[str, Any], path: Path = DATA_PATH) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def format_stars(stars: int | None) -> str:
    if stars is None:
        return "★ n/a"
    if stars < 1000:
        return f"★ {stars}"
    if stars < 10_000:
        value = f"{stars / 1000:.1f}".rstrip("0").rstrip(".")
        return f"★ {value}k"
    return f"★ {stars / 1000:.0f}k"


def repo_freshness(repo: dict[str, Any], snapshot_date: str, lang: str) -> str:
    en = lang == "en"
    pushed = repo.get("pushed_at") or ""
    month = pushed[:7]
    if repo.get("archived"):
        label = "archived" if en else "已归档"
        return f"{label} · {month}" if month else label
    if not month:
        return "pushed n/a" if en else "提交时间未知"
    stale = False
    try:
        stale = (date.fromisoformat(snapshot_date) - date.fromisoformat(pushed)).days > STALE_AFTER_DAYS
    except ValueError:
        pass
    if stale:
        return f"stale · pushed {month}" if en else f"停滞 · 最后提交 {month}"
    return f"pushed {month}" if en else f"更新于 {month}"


def citation_label(citations: dict[str, Any] | None, lang: str) -> str:
    citations = citations or {}
    count = citations.get("count")
    source = citations.get("source") or "OpenAlex"
    as_of = citations.get("as_of") or ""
    month = as_of[:7] if as_of else "n/a"
    if count is None:
        return f"citations n/a ({source})" if lang == "en" else f"被引 n/a（{source}）"
    if lang == "en":
        return f"{count} citations ({source}, {month})"
    return f"被引 {count}（{source}，{month}）"


def format_meta(item: dict[str, Any], kind: str, lang: str, snapshot_date: str) -> str:
    en = lang == "en"
    meta = item.get("meta") or {}
    repo = item.get("repo") or {}

    if kind in {"skill", "tool", "system"}:
        parts = [
            format_stars(repo.get("stars")),
            repo.get("license") or "license n/a",
            repo_freshness(repo, snapshot_date, lang),
        ]
        if kind == "skill":
            agents = meta.get("agents") or []
            if agents:
                parts.append(" / ".join(agents))
        elif kind == "tool":
            if meta.get("form"):
                parts.append(meta["form"])
        else:
            engines = meta.get("engines") or []
            if engines:
                parts.append(", ".join(engines) if en else "、".join(engines))
            deploy = [DEPLOY_LABELS.get(code, (code, code))[0 if en else 1] for code in meta.get("deploy") or []]
            if deploy:
                parts.append(" / ".join(deploy))
        return " · ".join(parts)

    if kind == "doc":
        doc_type = DOC_TYPE_LABELS.get(meta.get("doc_type", ""), (meta.get("doc_type", ""), meta.get("doc_type", "")))
        checked = meta.get("checked", "n/a")
        if en:
            return f"{meta.get('publisher', 'n/a')} · {doc_type[0]} · checked {checked}"
        return f"{meta.get('publisher', 'n/a')} · {doc_type[1]} · 核验于 {checked}"

    if kind == "paper":
        venue = meta.get("venue", "n/a")
        arxiv_id = meta.get("arxiv_id", "n/a")
        if en:
            status = "peer-reviewed" if meta.get("peer_reviewed") else "preprint"
            return f"{citation_label(item.get('metrics', {}).get('citations'), lang)} · {venue} · {status} · arXiv:{arxiv_id}"
        status = "同行评审" if meta.get("peer_reviewed") else "预印本"
        return f"{citation_label(item.get('metrics', {}).get('citations'), lang)} · {venue} · {status} · arXiv:{arxiv_id}"

    if kind == "industry":
        affiliation = AFFILIATION_LABELS.get(meta.get("affiliation", ""), (meta.get("affiliation", ""), meta.get("affiliation", "")))
        methodology = METHODOLOGY_LABELS.get(meta.get("methodology", ""), (meta.get("methodology", ""), meta.get("methodology", "")))
        parts = [meta.get("published", "n/a")]
        if en:
            parts += [affiliation[0], f"methodology {methodology[0]}"]
        else:
            parts += [affiliation[1], f"方法论{methodology[1]}"]
        if meta.get("sample"):
            parts.append(meta["sample"])
        return " · ".join(parts)

    if kind == "commercial":
        category = CATEGORY_LABELS.get(meta.get("category", ""), (meta.get("category", ""), meta.get("category", "")))
        parts = [category[0 if en else 1]]
        price = meta.get("starting_price")
        if price:
            parts.append(f"from {price}" if en else f"{price} 起")
        else:
            parts.append("pricing on request" if en else "需联系销售")
        engines = meta.get("engines")
        if engines:
            count = engines.get("count", "")
            unit = engines.get("unit", "engines")
            if en:
                parts.append(f"covers {count} {unit}")
            else:
                parts.append(f"覆盖 {count} 个{'模型' if unit == 'models' else '引擎'}")
        return " · ".join(parts)

    raise ValueError(f"Unknown kind: {kind}")


def render_all(data: dict[str, Any], templates_dir: Path = TEMPLATES_DIR) -> dict[str, str]:
    env = Environment(
        loader=FileSystemLoader(str(templates_dir)),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
        keep_trailing_newline=True,
        autoescape=False,
    )
    sections: dict[str, dict[str, Any]] = {}
    for sec in data["sections"]:
        entries = [{**item, "_kind": sec["kind"]} for item in sec["items"]]
        sections[sec["id"]] = {"id": sec["id"], "kind": sec["kind"], "entries": entries}

    snapshot = data["snapshot"]
    snapshot_date = snapshot["date"]

    def meta(item: dict[str, Any], lang: str) -> str:
        return format_meta(item, item["_kind"], lang, snapshot_date)

    ctx = {
        "sections": sections,
        "snapshot_date": snapshot_date,
        "snapshot_month": snapshot_date[:7],
        "citations_source": snapshot.get("citations_source", "OpenAlex"),
        "meta": meta,
    }
    outputs: dict[str, str] = {}
    for out_name, template_name in README_TEMPLATES.items():
        outputs[out_name] = env.get_template(template_name).render(**ctx)
    return outputs


def render_and_write(data: dict[str, Any], root: Path = ROOT) -> dict[str, str]:
    outputs = render_all(data)
    for name, content in outputs.items():
        (root / name).write_text(content, encoding="utf-8")
    return outputs


def github_token() -> str | None:
    for env_name in ("GITHUB_TOKEN", "GH_TOKEN"):
        token = os.environ.get(env_name)
        if token:
            return token
    try:
        result = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, timeout=10, check=False)
    except (OSError, subprocess.SubprocessError):
        return None
    if result.returncode == 0 and result.stdout.strip():
        return result.stdout.strip()
    return None


def http_get_json(url: str, headers: dict[str, str] | None = None, timeout: int = 30, retries: int = 3) -> Any:
    last_error: Exception | None = None
    request_headers = {
        "User-Agent": "awesome-geo-stack-metadata-refresh",
        "Accept": "application/json",
        **(headers or {}),
    }
    for attempt in range(retries):
        request = urllib.request.Request(url, headers=request_headers)
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return json.load(response)
        except urllib.error.HTTPError as exc:
            last_error = exc
            if exc.code in (403, 429, 500, 502, 503) and attempt + 1 < retries:
                time.sleep(3 * (attempt + 1))
                continue
            raise
        except (urllib.error.URLError, TimeoutError) as exc:
            last_error = exc
            if attempt + 1 < retries:
                time.sleep(3 * (attempt + 1))
                continue
            raise
    raise RuntimeError(f"GET {url} failed: {last_error}")


def refresh_github(data: dict[str, Any], today: str, token: str | None = None, fetcher: Fetcher = http_get_json) -> None:
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    for section in data["sections"]:
        for item in section["items"]:
            repo = item.get("repo")
            if not repo:
                continue
            full_name = repo["full_name"]
            payload = fetcher(f"https://api.github.com/repos/{full_name}", headers=headers)
            license_info = payload.get("license") or {}
            repo.update(
                {
                    "stars": payload.get("stargazers_count"),
                    "license": license_info.get("spdx_id") or "NOASSERTION",
                    "pushed_at": (payload.get("pushed_at") or "")[:10],
                    "archived": bool(payload.get("archived")),
                    "fetched_at": today,
                }
            )


def refresh_citations(data: dict[str, Any], today: str, fetcher: Fetcher = http_get_json) -> None:
    source = data["snapshot"].get("citations_source", "OpenAlex")
    for section in data["sections"]:
        if section["kind"] != "paper":
            continue
        for item in section["items"]:
            arxiv_id = item["meta"]["arxiv_id"]
            url = (
                "https://api.openalex.org/works"
                f"?filter=doi:10.48550/arxiv.{arxiv_id}"
                "&select=display_name,cited_by_count,publication_year&per_page=1"
            )
            payload = fetcher(url)
            results = payload.get("results") or []
            count = results[0].get("cited_by_count") if results else None
            if count is None:
                print(f"warning: no {source} record found for arXiv:{arxiv_id}", file=sys.stderr)
            item["metrics"] = {"citations": {"count": count, "source": source, "as_of": today}}


def cmd_render(args: argparse.Namespace) -> int:
    data = load_data()
    outputs = render_all(data)
    if args.check:
        stale = []
        for name, content in outputs.items():
            path = ROOT / name
            current = path.read_text(encoding="utf-8") if path.exists() else None
            if current != content:
                stale.append(name)
        if stale:
            print(
                "README files are out of date: " + ", ".join(stale) + ". Run: uv run python scripts/geo_stack.py render",
                file=sys.stderr,
            )
            return 1
        print("README files are up to date.")
        return 0
    for name, content in outputs.items():
        (ROOT / name).write_text(content, encoding="utf-8")
        print("wrote", name)
    return 0


def cmd_refresh(args: argparse.Namespace) -> int:
    data = load_data()
    today = datetime.now(timezone.utc).date().isoformat()
    refresh_github(data, today, token=github_token())
    refresh_citations(data, today)
    data["snapshot"]["date"] = today
    save_data(data)
    render_and_write(data)
    print(f"refreshed metadata snapshot {today}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    render_parser = subparsers.add_parser("render", help="Render README files from data/resources.json and templates/.")
    render_parser.add_argument("--check", action="store_true", help="Exit non-zero if README files are out of date.")
    render_parser.set_defaults(func=cmd_render)
    refresh_parser = subparsers.add_parser("refresh", help="Refresh GitHub and OpenAlex metadata, then render README files.")
    refresh_parser.set_defaults(func=cmd_refresh)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
