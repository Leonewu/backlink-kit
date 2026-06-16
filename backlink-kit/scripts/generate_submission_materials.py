#!/usr/bin/env python3
"""Generate backlink submission Markdown and copy-friendly HTML."""

from __future__ import annotations

import argparse
import html
import json
import re
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlparse


@dataclass
class Product:
    name: str
    website_url: str
    primary_category: str
    secondary_categories: str
    support_email: str
    logo_url: str
    screenshot_url: str
    tagline: str
    one_line: str
    short_description: str
    long_description: str
    problem: str
    target_users: str
    key_features: list[str]
    pricing: str
    keywords: str
    anchor_text: str
    alternative_anchor_text: str
    backlink_sentence: str


def kebab_slug(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return re.sub(r"-+", "-", slug)


def domain_from_url(url: str) -> str:
    parsed = urlparse(url if "://" in url else f"https://{url}")
    host = parsed.netloc or parsed.path
    return host.lower().removeprefix("www.").rstrip("/")


def domain_stem(domain: str) -> str:
    parts = domain.split(".")
    if len(parts) >= 2:
        return "".join(parts[:-1])
    return domain.replace(".", "")


def directory_rows(product: Product) -> list[dict[str, str]]:
    slug = kebab_slug(product.name)
    domain = domain_from_url(product.website_url)
    stem = domain_stem(domain)
    utm = slug
    startup_base = f"https://startupfa.me/s/{domain}"

    return [
        {
            "name": "Turbo0",
            "label": "Listed on Turbo0",
            "target": f"https://turbo0.com/item/{slug}",
            "badge": "https://img.turbo0.com/badge-listed-dark.svg",
            "notes": "Product page pattern: /item/{product-slug}.",
        },
        {
            "name": "Findly.tools",
            "label": "Featured on Findly.tools",
            "target": f"https://findly.tools/{slug}?utm_source={utm}",
            "badge": "https://findly.tools/badges/findly-tools-badge-dark.svg",
            "notes": "Product page pattern: /{product-slug}?utm_source={product-slug}.",
        },
        {
            "name": "yo.directory",
            "label": "Featured on yo.directory",
            "target": "https://yo.directory/",
            "badge": "https://cdn.prod.website-files.com/65c1546fa73ea974db789e3d/65e1e171f89ebfa7bd0129ac_yodirectory-featured.png",
            "notes": "Use homepage until a product listing URL is confirmed.",
        },
        {
            "name": "ShowMeBestAI",
            "label": "Featured on ShowMeBestAI",
            "target": "https://showmebest.ai",
            "badge": "https://showmebest.ai/badge/feature-badge-dark.webp",
            "notes": "Use no trailing slash.",
        },
        {
            "name": "NewTool.site",
            "label": "Featured on NewTool.site",
            "target": f"https://newtool.site/item/{slug}",
            "badge": "https://newtool.site/badges/newtool-dark.svg",
            "notes": "Product page pattern: /item/{product-slug}.",
        },
        {
            "name": "Startup Fame",
            "label": "Featured on Startup Fame",
            "target": f"{startup_base}?utm_source={domain}",
            "badge": "https://startupfa.me/badges/featured/dark.webp",
            "notes": "Some approved URLs include an unguessable suffix, for example domain-546. Confirm after submission.",
        },
        {
            "name": "Dang.ai",
            "label": "Featured on Dang.ai",
            "target": "https://dang.ai/",
            "badge": "https://assets.dang.ai/badges/dang-verified-dark.png",
            "notes": "Use homepage until a product listing URL is confirmed.",
        },
        {
            "name": "Submit AI Tools",
            "label": "Featured on Submit AI Tools",
            "target": "https://submitaitools.org/",
            "badge": "https://submitaitools.org/static_submitaitools/images/submitaitools.png",
            "notes": "Use homepage until a product listing URL is confirmed.",
        },
        {
            "name": "ToolFame",
            "label": "Featured on ToolFame",
            "target": f"https://toolfame.com/item/{slug}",
            "badge": "https://toolfame.com/badge-dark.svg",
            "notes": "Product page pattern: /item/{product-slug}.",
        },
        {
            "name": "AIDirs",
            "label": "Listed on AIDirs",
            "target": "https://aidirs.org/",
            "badge": "https://aidirs.org/badges/badge-listed-dark.svg",
            "notes": "Use homepage until a product listing URL is confirmed.",
        },
        {
            "name": "DirOnix",
            "label": "Featured on DirOnix",
            "target": "https://dironix.com/",
            "badge": "https://dironix.com/bage.png",
            "notes": "Original badge. Dark URL variants have returned HTML.",
        },
        {
            "name": "Acid Tools",
            "label": "Featured on Acid Tools",
            "target": f"https://acidtools.com/ai/{stem}",
            "badge": "https://acidtools.com/assets/images/badge-dark.png",
            "notes": "Product page pattern uses compact domain stem, not product slug.",
        },
        {
            "name": "Product Wing",
            "label": "Featured on Product Wing",
            "target": f"https://productwing.com/product/{stem}",
            "badge": "https://productwing.com/assets/images/badge-dark.png",
            "notes": "Product page pattern uses compact domain stem.",
        },
        {
            "name": "Dofollow.Tools",
            "label": "Featured on Dofollow.Tools",
            "target": "https://dofollow.tools/",
            "badge": "https://dofollow.tools/badge/badge_dark.svg",
            "notes": "Use homepage until a product listing URL is confirmed.",
        },
        {
            "name": "DeepLaunch.io",
            "label": "Featured on DeepLaunch.io",
            "target": "https://deeplaunch.io/",
            "badge": "https://deeplaunch.io/badge/badge_dark.svg",
            "notes": "Use homepage until a product listing URL is confirmed.",
        },
        {
            "name": "Fazier",
            "label": "Featured on Fazier",
            "target": f"https://fazier.com/launches/{domain}",
            "badge": "https://fazier.com/api/v1//public/badges/launch_badges.svg?badge_type=launched&theme=dark",
            "notes": "Product page pattern uses full domain.",
        },
        {
            "name": "OpenHunts Club",
            "label": "OpenHunts Club Member",
            "target": "https://openhunts.com",
            "badge": "https://cdn.openhunts.com/badges/club.webp",
            "notes": "Replaces AgentHunter, which may be unreachable.",
        },
        {
            "name": "Days Launch",
            "label": "Featured on Days Launch",
            "target": "https://dayslaunch.com/",
            "badge": "https://dayslaunch.com/badages-awards.svg",
            "notes": "Original badge. Dark URL variants have returned HTML.",
        },
        {
            "name": "Unite List",
            "label": "Featured on Unite List",
            "target": f"https://unitelist.com/product/{stem}",
            "badge": "https://unitelist.com/assets/images/badge-dark.png",
            "notes": "Product page pattern uses compact domain stem.",
        },
        {
            "name": "IndieAI Directory",
            "label": "Listed on IndieAI Directory",
            "target": "https://indieai.directory/",
            "badge": "text fallback",
            "notes": "Use text badge unless a real badge is provided.",
        },
    ]


def long_description_markdown(product: Product) -> str:
    features = "\n".join(f"- {item}" for item in product.key_features)
    return f"{product.long_description.strip()}\n\nKey features include:\n\n{features}".strip()


def long_description_plain(product: Product) -> str:
    features = "; ".join(item.lstrip("- ").strip() for item in product.key_features)
    return f"{product.long_description.strip()}\n\nKey features include: {features}".strip()


def markdown(product: Product) -> str:
    rows = directory_rows(product)
    table = "\n".join(
        f"| {row['name']} | {row['target']} | {row['notes']} |"
        for row in rows
    )
    return f"""# {product.name} Backlink Submission Materials

## Basic Info

Product name: {product.name}

Website URL: {product.website_url}

Primary category: {product.primary_category}

Secondary categories: {product.secondary_categories}

Support email: {product.support_email}

Logo URL: {product.logo_url}

Suggested screenshot / preview URL: {product.screenshot_url}

## Short Copy

Tagline:

> {product.tagline}

One-line description:

> {product.one_line}

Short description:

> {product.short_description}

Long description:

{long_description_markdown(product)}

## Common Form Answers

What problem does it solve?

> {product.problem}

Who is it for?

> {product.target_users}

Key features:

> {'; '.join(product.key_features)}

Pricing:

> {product.pricing}

Keywords / tags:

> {product.keywords}

Suggested anchor text:

> {product.anchor_text}

Alternative anchor text:

> {product.alternative_anchor_text}

Backlink sentence:

> {product.backlink_sentence}

## Directory Checklist

Candidate listing URLs are inferred from product name and domain. Verify each URL after submission because some directories add opaque IDs or hash suffixes.

| Directory | Suggested footer target | Notes |
| --- | --- | --- |
{table}
"""


def copy_button(target: str, label: str = "Copy") -> str:
    return f'<button type="button" data-copy-target="{target}">{html.escape(label)}</button>'


def html_doc(product: Product, markdown_text: str) -> str:
    rows = directory_rows(product)
    directory_html = "\n".join(
        f"<tr><td>{html.escape(row['name'])}</td><td><code>{html.escape(row['target'])}</code></td><td>{html.escape(row['notes'])}</td><td>{copy_button('target-' + str(index))}<textarea id=\"target-{index}\" hidden>{html.escape(row['target'])}</textarea></td></tr>"
        for index, row in enumerate(rows)
    )
    fields = [
        ("Product name", product.name),
        ("Website URL", product.website_url),
        ("Primary category", product.primary_category),
        ("Secondary categories", product.secondary_categories),
        ("Support email", product.support_email),
        ("Logo URL", product.logo_url),
        ("Screenshot URL", product.screenshot_url),
        ("Tagline", product.tagline),
        ("One-line description", product.one_line),
        ("Short description", product.short_description),
        ("Problem solved", product.problem),
        ("Target users", product.target_users),
        ("Key features", "\n".join(product.key_features)),
        ("Pricing", product.pricing),
        ("Keywords", product.keywords),
        ("Suggested anchor text", product.anchor_text),
        ("Alternative anchor text", product.alternative_anchor_text),
        ("Backlink sentence", product.backlink_sentence),
    ]
    field_html = "\n".join(
        f"<section class=\"field\"><div><h2>{html.escape(label)}</h2><pre id=\"field-{index}\">{html.escape(value)}</pre></div>{copy_button('field-' + str(index))}</section>"
        for index, (label, value) in enumerate(fields)
    )
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(product.name)} Backlink Materials</title>
  <style>
    :root {{ color-scheme: dark; --bg:#0c0e10; --panel:#14171a; --line:rgba(232,234,238,.12); --text:#e8eaee; --muted:#8e95a0; --accent:#8aafce; }}
    body {{ margin:0; background:var(--bg); color:var(--text); font:14px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",system-ui,sans-serif; }}
    main {{ width:min(1120px, calc(100% - 40px)); margin:0 auto; padding:40px 0 80px; }}
    h1 {{ margin:0 0 8px; font-size:34px; line-height:1.1; }}
    h2 {{ margin:0 0 8px; font-size:13px; color:var(--accent); text-transform:uppercase; letter-spacing:.08em; }}
    p {{ color:var(--muted); }}
    button {{ border:1px solid var(--line); border-radius:8px; padding:8px 11px; color:var(--text); background:rgba(255,255,255,.05); cursor:pointer; }}
    button:hover {{ border-color:var(--accent); }}
    .field, .long, .full {{ display:grid; grid-template-columns:minmax(0,1fr) auto; gap:16px; align-items:start; margin:14px 0; padding:16px; border:1px solid var(--line); border-radius:10px; background:var(--panel); }}
    pre {{ margin:0; white-space:pre-wrap; word-break:break-word; color:var(--text); font:13px/1.55 ui-monospace,SFMono-Regular,Menlo,monospace; }}
    .mode {{ display:flex; gap:10px; margin:0 0 12px; color:var(--muted); }}
    table {{ width:100%; border-collapse:collapse; margin-top:16px; overflow:hidden; border:1px solid var(--line); border-radius:10px; }}
    th, td {{ padding:10px; border-bottom:1px solid var(--line); text-align:left; vertical-align:top; }}
    th {{ color:var(--accent); font-size:12px; text-transform:uppercase; letter-spacing:.08em; }}
    code {{ color:#c5cad3; }}
    .toast {{ position:fixed; right:18px; bottom:18px; padding:10px 12px; border:1px solid var(--line); border-radius:8px; background:#172027; color:var(--text); opacity:0; transform:translateY(8px); transition:.16s ease; }}
    .toast[data-show="true"] {{ opacity:1; transform:translateY(0); }}
  </style>
</head>
<body>
  <main>
    <h1>{html.escape(product.name)} Backlink Submission Materials</h1>
    <p>Open this file locally and click copy next to any field. Long description defaults to Markdown.</p>
    {field_html}
    <section class="long">
      <div>
        <h2>Long description</h2>
        <div class="mode">
          <label><input type="radio" name="long-mode" value="markdown" checked /> Markdown</label>
          <label><input type="radio" name="long-mode" value="plain" /> Plain text</label>
        </div>
        <pre id="long-description">{html.escape(long_description_markdown(product))}</pre>
        <textarea id="long-description-markdown" hidden>{html.escape(long_description_markdown(product))}</textarea>
        <textarea id="long-description-plain" hidden>{html.escape(long_description_plain(product))}</textarea>
      </div>
      {copy_button('long-description', 'Copy long description')}
    </section>
    <section class="full">
      <div>
        <h2>Full Markdown</h2>
        <pre id="full-markdown">{html.escape(markdown_text)}</pre>
      </div>
      {copy_button('full-markdown', 'Copy all Markdown')}
    </section>
    <h2>Directory Checklist</h2>
    <p>Candidate listing URLs are inferred. Verify them before using them in a live footer.</p>
    <table>
      <thead><tr><th>Directory</th><th>Suggested target</th><th>Notes</th><th>Copy</th></tr></thead>
      <tbody>{directory_html}</tbody>
    </table>
  </main>
  <div class="toast" id="toast">Copied</div>
  <script>
    const toast = document.getElementById('toast');
    function getText(id) {{
      if (id === 'long-description') {{
        const mode = document.querySelector('input[name="long-mode"]:checked').value;
        return document.getElementById('long-description-' + mode).value;
      }}
      const el = document.getElementById(id);
      return el.value ?? el.textContent;
    }}
    function flash() {{
      toast.dataset.show = 'true';
      window.setTimeout(() => toast.dataset.show = 'false', 1000);
    }}
    document.addEventListener('change', (event) => {{
      if (event.target.name === 'long-mode') {{
        document.getElementById('long-description').textContent = getText('long-description');
      }}
    }});
    async function copyText(text) {{
      if (navigator.clipboard && window.isSecureContext) {{
        await navigator.clipboard.writeText(text);
        return;
      }}
      const helper = document.createElement('textarea');
      helper.value = text;
      helper.setAttribute('readonly', '');
      helper.style.position = 'fixed';
      helper.style.left = '-9999px';
      document.body.appendChild(helper);
      helper.select();
      document.execCommand('copy');
      helper.remove();
    }}
    document.addEventListener('click', async (event) => {{
      const button = event.target.closest('button[data-copy-target]');
      if (!button) return;
      await copyText(getText(button.dataset.copyTarget));
      flash();
    }});
  </script>
</body>
</html>
"""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--product-name", required=True)
    parser.add_argument("--website-url", required=True)
    parser.add_argument("--primary-category", default="AI Tool")
    parser.add_argument("--secondary-categories", default="AI, Productivity, Web App")
    parser.add_argument("--support-email", default="")
    parser.add_argument("--logo-url", default="")
    parser.add_argument("--screenshot-url", default="")
    parser.add_argument("--tagline", required=True)
    parser.add_argument("--one-line", required=True)
    parser.add_argument("--short-description", required=True)
    parser.add_argument("--long-description", required=True)
    parser.add_argument("--problem", required=True)
    parser.add_argument("--target-users", required=True)
    parser.add_argument("--feature", action="append", required=True)
    parser.add_argument("--pricing", default="Freemium or paid plans, depending on the product.")
    parser.add_argument("--keywords", required=True)
    parser.add_argument("--anchor-text", default="")
    parser.add_argument("--alternative-anchor-text", default="")
    parser.add_argument("--backlink-sentence", default="")
    parser.add_argument("--output-dir", default=".backlink-kit")
    parser.add_argument("--basename", default="backlink-submission-materials")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    product = Product(
        name=args.product_name,
        website_url=args.website_url.rstrip("/"),
        primary_category=args.primary_category,
        secondary_categories=args.secondary_categories,
        support_email=args.support_email,
        logo_url=args.logo_url,
        screenshot_url=args.screenshot_url,
        tagline=args.tagline,
        one_line=args.one_line,
        short_description=args.short_description,
        long_description=args.long_description,
        problem=args.problem,
        target_users=args.target_users,
        key_features=args.feature,
        pricing=args.pricing,
        keywords=args.keywords,
        anchor_text=args.anchor_text or args.primary_category,
        alternative_anchor_text=args.alternative_anchor_text or args.product_name,
        backlink_sentence=args.backlink_sentence or f"Discover {args.product_name}, {args.one_line.rstrip('.').lower()}.",
    )
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    md = markdown(product)
    md_path = out_dir / f"{args.basename}.md"
    html_path = out_dir / f"{args.basename}.html"
    md_path.write_text(md, encoding="utf-8")
    html_path.write_text(html_doc(product, md), encoding="utf-8")
    print(json.dumps({"markdown": str(md_path), "html": str(html_path)}, indent=2))


if __name__ == "__main__":
    main()
