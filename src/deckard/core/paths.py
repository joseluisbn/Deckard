from pathlib import Path
from src.deckard.core.osdetect import is_windows

def normalize_path(path: str) -> str:
    """
    Normalize a path depending on the OS.
    - On Linux: return as-is.
    - On Windows: convert to WSL path.
    """
    if not is_windows():
        return path

    p = Path(path).resolve()
    drive = p.drive[0].lower()
    rest = str(p).replace(f"{p.drive}\\", "").replace("\\", "/")
    return f"/mnt/{drive}/{rest}"
