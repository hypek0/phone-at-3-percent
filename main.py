# A phone battery’s final message to the one person not listening.
from pathlib import Path


def main():
    fragments = [
        "3%, 11:58 p.m.: ",
        "I dimmed, ",
        "killed your maps, ",
        "and died announcing ",
        "'low battery' ",
        "to the one person ",
        "not listening.",
    ]
    text = "".join(fragments)
    assert 1 <= len(text) <= 140, len(text)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
