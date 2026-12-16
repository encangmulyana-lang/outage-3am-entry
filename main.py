import os
from pathlib import Path

ENTRY = "03:00 status: all systems operational. The only outage is the on-call engineer — degraded, at 4%, no charger in sight."


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
