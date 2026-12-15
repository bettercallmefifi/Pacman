from pathlib import Path


def asset_path(relative_path: str) -> Path:
    """Return the absolute path of a game asset."""

    assets = Path(__file__).resolve().parents[1] / "assets"

    return assets / relative_path
