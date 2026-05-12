def normalize_severity(semgrep_severity: str) -> str:
    """
    Map Semgrep severities to a unified severity model.
    """
    mapping = {
        "ERROR": "CRITICAL",
        "WARNING": "HIGH",
        "INFO": "LOW",
        "EXPERIMENTAL": "LOW",
    }
    return mapping.get(semgrep_severity.upper(), "LOW")
