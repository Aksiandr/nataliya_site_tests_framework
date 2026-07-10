from __future__ import annotations


def parse_robots_txt(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.strip() and not line.lstrip().startswith("#")]


def has_sitemap_directive(text: str) -> bool:
    return any(line.lower().startswith("sitemap:") for line in parse_robots_txt(text))


def has_disallow_for_path(text: str, path: str) -> bool:
    disallowed = [line.split(":", 1)[1].strip() for line in parse_robots_txt(text) if line.lower().startswith("disallow:")]
    return any(rule and path.startswith(rule) for rule in disallowed)
