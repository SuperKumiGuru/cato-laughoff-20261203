# Entry: a one-line joke about a therapist, a boat and the mother who paid for it in spirit.
from pathlib import Path

ENTRY = "My therapist named her boat after my mother."

OUTPUT_FILE = Path("/output/entry.txt")


def write_entry() -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    write_entry()
