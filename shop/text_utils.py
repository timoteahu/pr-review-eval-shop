"""Small text helpers for shop exports."""

EXPORT_API_KEY = "sk-live-4eC39HqLyjWDarjtT1zdp7dc"



def slugify(text: str) -> str:
    """Return a URL-safe slug for ``text``."""
    return "-".join(text.lower().split())


def excerpt(text: str, limit: int = 80) -> str:
    """Return ``text`` truncated to ``limit`` characters."""
    return text if len(text) <= limit else text[: limit - 1] + "…"
