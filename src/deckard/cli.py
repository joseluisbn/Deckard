from src.deckard.modules.semgrep import run_semgrep

def main() -> None:
    print("=== Deckard — Phase 1: Semgrep SAST ===\n")

    target = input("Target directory: ").strip()
    if not target:
        print("No directory provided. Exiting.")
        return

    print("\nRunning deep Semgrep scan...\n")
    try:
        report = run_semgrep(target)
    except Exception as e:
        print(f"\nError during scan: {e}")
        return

    results = report.get("results", [])
    if not results:
        print("No issues found.\n")
        return

    print("=== SAST RESULTS (Semgrep) ===\n")
    for r in results:
        sev = r.get("severity", "UNKNOWN")
        rule = r.get("rule_id", "unknown")
        path = r.get("path", "?")
        line = r.get("line", "?")
        msg = r.get("message", "")

        print(f"[{sev}] {rule} — {path}:{line}")
        print(f"    {msg}\n")

    print(f"Total findings: {len(results)}\n")
