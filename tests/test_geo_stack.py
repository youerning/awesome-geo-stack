from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import geo_stack  # noqa: E402

SNAPSHOT = "2026-12-18"


def make_item(kind: str, **meta):
    return {"id": "demo", "name": "Demo", "url": "https://example.com", "description": {"en": "Demo.", "zh": "示例。"}, "meta": meta, "_kind": kind}


def test_format_stars():
    assert geo_stack.format_stars(None) == "★ n/a"
    assert geo_stack.format_stars(42) == "★ 42"
    assert geo_stack.format_stars(999) == "★ 999"
    assert geo_stack.format_stars(1000) == "★ 1k"
    assert geo_stack.format_stars(1042) == "★ 1k"
    assert geo_stack.format_stars(4418) == "★ 4.4k"
    assert geo_stack.format_stars(12374) == "★ 12k"
    assert geo_stack.format_stars(36137) == "★ 36k"


def test_repo_freshness():
    active = {"pushed_at": "2026-12-16", "archived": False}
    assert geo_stack.repo_freshness(active, SNAPSHOT, "en") == "pushed 2026-12"
    assert geo_stack.repo_freshness(active, SNAPSHOT, "zh") == "更新于 2026-12"

    stale = {"pushed_at": "2025-06-01", "archived": False}
    assert geo_stack.repo_freshness(stale, SNAPSHOT, "en") == "stale · pushed 2025-06"
    assert geo_stack.repo_freshness(stale, SNAPSHOT, "zh") == "停滞 · 最后提交 2025-06"

    archived = {"pushed_at": "2026-01-02", "archived": True}
    assert geo_stack.repo_freshness(archived, SNAPSHOT, "en") == "archived · 2026-01"
    assert geo_stack.repo_freshness(archived, SNAPSHOT, "zh") == "已归档 · 2026-01"
    assert geo_stack.repo_freshness({"archived": True}, SNAPSHOT, "en") == "archived"

    missing = {}
    assert geo_stack.repo_freshness(missing, SNAPSHOT, "en") == "pushed n/a"
    assert geo_stack.repo_freshness(missing, SNAPSHOT, "zh") == "提交时间未知"


def test_citation_label():
    citations = {"count": 403, "source": "OpenAlex", "as_of": "2026-12-18"}
    assert geo_stack.citation_label(citations, "en") == "403 citations (OpenAlex, 2026-12)"
    assert geo_stack.citation_label(citations, "zh") == "被引 403（OpenAlex，2026-12）"
    assert geo_stack.citation_label(None, "en") == "citations n/a (OpenAlex)"
    assert geo_stack.citation_label({"count": None}, "zh") == "被引 n/a（OpenAlex）"


def test_meta_skill():
    item = make_item("skill", agents=["Claude Code", "Codex"])
    item["repo"] = {"stars": 4418, "license": "MIT", "pushed_at": "2026-12-14", "archived": False}
    assert geo_stack.format_meta(item, "skill", "en", SNAPSHOT) == "★ 4.4k · MIT · pushed 2026-12 · Claude Code / Codex"
    assert geo_stack.format_meta(item, "skill", "zh", SNAPSHOT) == "★ 4.4k · MIT · 更新于 2026-12 · Claude Code / Codex"


def test_meta_tool_and_missing_fields():
    item = make_item("tool", form="MCP server")
    item["repo"] = {"full_name": "x/y"}
    assert geo_stack.format_meta(item, "tool", "en", SNAPSHOT) == "★ n/a · license n/a · pushed n/a · MCP server"


def test_meta_system():
    item = make_item("system", engines=["ChatGPT", "Claude", "AI Overviews"], deploy=["self_hosted", "managed_cloud"])
    item["repo"] = {"stars": 906, "license": "MIT", "pushed_at": "2026-12-16", "archived": False}
    assert (
        geo_stack.format_meta(item, "system", "en", SNAPSHOT)
        == "★ 906 · MIT · pushed 2026-12 · ChatGPT, Claude, AI Overviews · self-hosted / managed cloud"
    )
    assert (
        geo_stack.format_meta(item, "system", "zh", SNAPSHOT)
        == "★ 906 · MIT · 更新于 2026-12 · ChatGPT、Claude、AI Overviews · 自托管 / 托管云"
    )


def test_meta_doc():
    item = make_item("doc", publisher="Google", doc_type="guide", checked="2026-12")
    assert geo_stack.format_meta(item, "doc", "en", SNAPSHOT) == "Google · guide · checked 2026-12"
    assert geo_stack.format_meta(item, "doc", "zh", SNAPSHOT) == "Google · 优化指南 · 核验于 2026-12"


def test_meta_paper():
    item = make_item("paper", arxiv_id="2311.09735", venue="KDD 2024", peer_reviewed=True)
    item["metrics"] = {"citations": {"count": 403, "source": "OpenAlex", "as_of": "2026-12-18"}}
    assert (
        geo_stack.format_meta(item, "paper", "en", SNAPSHOT)
        == "403 citations (OpenAlex, 2026-12) · KDD 2024 · peer-reviewed · arXiv:2311.09735"
    )
    assert (
        geo_stack.format_meta(item, "paper", "zh", SNAPSHOT)
        == "被引 403（OpenAlex，2026-12） · KDD 2024 · 同行评审 · arXiv:2311.09735"
    )
    preprint = make_item("paper", arxiv_id="2404.07981", venue="arXiv preprint", peer_reviewed=False)
    preprint["metrics"] = {"citations": {"count": 107, "source": "OpenAlex", "as_of": "2026-12-18"}}
    assert "· preprint · arXiv:2404.07981" in geo_stack.format_meta(preprint, "paper", "en", SNAPSHOT)
    assert "· 预印本 · arXiv:2404.07981" in geo_stack.format_meta(preprint, "paper", "zh", SNAPSHOT)


def test_meta_industry():
    item = make_item("industry", published="2025-11", affiliation="vendor", methodology="public", sample="13,770 domains")
    assert (
        geo_stack.format_meta(item, "industry", "en", SNAPSHOT)
        == "2025-11 · vendor research · methodology public · 13,770 domains"
    )
    assert (
        geo_stack.format_meta(item, "industry", "zh", SNAPSHOT)
        == "2025-11 · 厂商研究 · 方法论公开 · 13,770 domains"
    )
    no_sample = make_item("industry", published="2026-01", affiliation="independent", methodology="partial", sample=None)
    assert (
        geo_stack.format_meta(no_sample, "industry", "en", SNAPSHOT)
        == "2026-01 · independent research · methodology partial"
    )


def test_meta_commercial():
    item = make_item("commercial", category="aeo_geo", starting_price="$295/mo", engines={"count": "11+", "unit": "models"})
    assert (
        geo_stack.format_meta(item, "commercial", "en", SNAPSHOT)
        == "AEO/GEO platform · from $295/mo · covers 11+ models"
    )
    assert (
        geo_stack.format_meta(item, "commercial", "zh", SNAPSHOT)
        == "AEO/GEO 平台 · $295/mo 起 · 覆盖 11+ 个模型"
    )
    contact = make_item("commercial", category="seo_ai_visibility", starting_price=None, engines=None)
    assert geo_stack.format_meta(contact, "commercial", "en", SNAPSHOT) == "SEO + AI visibility · pricing on request"
    assert geo_stack.format_meta(contact, "commercial", "zh", SNAPSHOT) == "SEO + AI 可见性 · 需联系销售"


def test_refresh_github_and_citations_with_fake_fetcher():
    data = {
        "schema_version": 1,
        "snapshot": {"date": "2026-12-18", "citations_source": "OpenAlex"},
        "sections": [
            {"id": "skills", "kind": "skill", "items": [{"id": "x", "repo": {"full_name": "o/r"}}]},
            {"id": "papers", "kind": "paper", "items": [{"id": "p", "meta": {"arxiv_id": "2311.09735"}, "metrics": {"citations": None}}]},
        ],
    }
    calls = []

    def fake_fetcher(url, headers=None):
        calls.append((url, headers))
        if "api.github.com/repos/o/r" in url:
            return {"stargazers_count": 12345, "license": {"spdx_id": "MIT"}, "pushed_at": "2026-12-01T10:00:00Z", "archived": False}
        if "api.openalex.org/works" in url:
            return {"results": [{"cited_by_count": 403}]}
        raise AssertionError(url)

    geo_stack.refresh_github(data, "2026-12-18", token="secret", fetcher=fake_fetcher)
    geo_stack.refresh_citations(data, "2026-12-18", fetcher=fake_fetcher)

    repo = data["sections"][0]["items"][0]["repo"]
    assert repo == {
        "full_name": "o/r",
        "stars": 12345,
        "license": "MIT",
        "pushed_at": "2026-12-01",
        "archived": False,
        "fetched_at": "2026-12-18",
    }
    assert calls[0][1]["Authorization"] == "Bearer secret"
    paper = data["sections"][1]["items"][0]
    assert paper["metrics"] == {"citations": {"count": 403, "source": "OpenAlex", "as_of": "2026-12-18"}}


def test_data_file_is_consistent():
    data = geo_stack.load_data()
    ids: set[str] = set()
    urls: set[str] = set()
    kinds = {"skill", "tool", "system", "doc", "paper", "industry", "commercial"}
    total = 0
    for section in data["sections"]:
        assert section["kind"] in kinds
        assert section["items"], section["id"]
        for item in section["items"]:
            total += 1
            assert item["id"] not in ids
            assert item["url"] not in urls
            ids.add(item["id"])
            urls.add(item["url"])
            for lang in ("en", "zh"):
                desc = item["description"][lang]
                assert desc.strip() and desc.endswith((".", "。", "！", "？")), (item["id"], lang)
            if section["kind"] in {"skill", "tool", "system"}:
                assert item["repo"]["full_name"].startswith(item["url"].removeprefix("https://github.com/").split("/")[0] + "/")
            if section["kind"] == "paper":
                assert item["meta"]["arxiv_id"] and item["meta"]["venue"]
    assert total == 66


def test_rendered_readmes_are_up_to_date():
    data = geo_stack.load_data()
    outputs = geo_stack.render_all(data)
    assert set(outputs) == {"README.md", "README.zh-CN.md"}
    for name, content in outputs.items():
        current = (ROOT / name).read_text(encoding="utf-8")
        assert current == content, f"{name} is out of date; run `uv run python scripts/geo_stack.py render`"
        assert "{{" not in content and "{%" not in content
