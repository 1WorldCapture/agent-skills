#!/usr/bin/env python3
from argparse import ArgumentParser
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import sys


TEXT_ATTRIBUTES = {"alt", "aria-label", "lang", "title"}
LINK_ATTRIBUTES = {"href", "src"}
PREFORMATTED = re.compile(rb"<(pre|code)\b[^>]*>.*?</\1\s*>", re.IGNORECASE | re.DOTALL)


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path.resolve()
        self.raw = self.path.read_bytes()
        self.structure = []
        self.anchors = set()
        self.references = []
        self.feed(self.raw.decode("utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        line, _ = self.getpos()
        signature = []
        for name, value in attrs:
            if (name == "id" or (tag == "a" and name == "name")) and value:
                self.anchors.add(value)
            if name in LINK_ATTRIBUTES and value is not None:
                self.references.append((tag, name, value, line))
            if name in TEXT_ATTRIBUTES or name in LINK_ATTRIBUTES:
                signature.append((name, None))
            elif (tag, name) != ("html", "style"):
                signature.append((name, value))
        self.structure.append((tag, sorted(signature)))

    def handle_endtag(self, tag):
        self.structure.append(("/" + tag, []))


def local_target(page, value):
    url = urlsplit(value)
    if url.scheme or url.netloc:
        return None
    path = (page.path.parent / unquote(url.path)).resolve() if url.path else page.path
    return path, url.query, unquote(url.fragment)


def external_links(page):
    return [(tag, name, value) for tag, name, value, _ in page.references
            if local_target(page, value) is None]


def local_assets(page):
    return [(tag, name, target) for tag, name, value, _ in page.references
            if tag not in {"a", "area"} and (target := local_target(page, value)) is not None]


def check_local_references(page, parsed_pages):
    issues = []
    for _, _, value, line in page.references:
        target = local_target(page, value)
        if target is None:
            continue
        path, _, fragment = target
        if path.is_dir() and (path / "index.html").is_file():
            path = path / "index.html"
        location = f"{page.path}:{line}"
        if not path.exists():
            issues.append(f"{location} 本地目标不存在：{value}")
        elif fragment and path.suffix.lower() in {".html", ".htm", ".xhtml"}:
            if path not in parsed_pages:
                parsed_pages[path] = Page(path)
            if fragment not in parsed_pages[path].anchors:
                issues.append(f"{location} HTML 锚点不存在：{value}")
    return issues


def main():
    parser = ArgumentParser(description="核对原始 HTML、译页和可选的译本目录。")
    parser.add_argument("source", type=Path, help="原页")
    parser.add_argument("translation", type=Path, help="译页")
    parser.add_argument("--catalog", type=Path, help="译本目录页")
    args = parser.parse_args()

    try:
        source = Page(args.source)
        translation = Page(args.translation)
        catalog = Page(args.catalog) if args.catalog else None
        issues = []
        if source.structure != translation.structure:
            issues.append("标签、结构属性或锚点与原页不一致。")
        if [m[0] for m in PREFORMATTED.finditer(source.raw)] != [
            m[0] for m in PREFORMATTED.finditer(translation.raw)
        ]:
            issues.append("代码或预格式化内容与原页不一致。")
        if local_assets(source) != local_assets(translation):
            issues.append("本地资源的解析路径与原页不一致。")
        if external_links(source) != external_links(translation):
            issues.append("外部链接与原页不一致。")

        pages = {source.path: source, translation.path: translation}
        issues.extend(check_local_references(translation, pages))
        if catalog is not None:
            issues.extend(check_local_references(catalog, pages))
    except (OSError, UnicodeError, ValueError) as error:
        print(f"无法检查 HTML：{error}", file=sys.stderr)
        return 1
    if issues:
        print("\n".join(issues), file=sys.stderr)
        return 1
    print("通过：结构、代码、资源和本地链接。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
