import os
from pathlib import Path

ENTRY = "3AM status: OPERATIONAL. Incident: on-call engineer down. Severity: critical. Root cause: sleep. Mitigation: coffee, ETA unknown."


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
