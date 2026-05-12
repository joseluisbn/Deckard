import json
from typing import Dict, Any, List

from src.deckard.core.runner import run_command
from src.deckard.core.paths import normalize_path
from src.deckard.core.normalize import normalize_severity

RULEPACKS: List[str] = [
    "p/security-audit",
    "p/security",
    "p/owasp-top-ten",
    "p/secrets",
    "p/ci",
]

def run_semgrep(target_dir: str) -> Dict[str, Any]:
    """
    Run Semgrep in deep-scan mode (Linux or Windows/WSL)
    and return a normalized report.
    """
    path = normalize_path(target_dir)

    cmd: List[str] = ["semgrep", "--json"]
    for rp in RULEPACKS:
        cmd += ["--config", rp]
    cmd.append(path)

    code, out, err = run_command(cmd)

    if code not in (0, 1):
        raise RuntimeError(f"Semgrep execution failed:\n{err}")

    raw = json.loads(out)
    normalized_results: List[Dict[str, Any]] = []

    for issue in raw.get("results", []):
        extra = issue.get("extra", {})
        start = issue.get("start", {})
        normalized_results.append({
            "engine": "semgrep",
            "type": "SAST",
            "severity": normalize_severity(extra.get("severity", "INFO")),
            "rule_id": issue.get("check_id"),
            "message": extra.get("message", ""),
            "path": issue.get("path"),
            "line": start.get("line"),
            "metadata": extra.get("metadata", {}),
        })

    return {
        "engine": "semgrep",
        "results": normalized_results,
    }
