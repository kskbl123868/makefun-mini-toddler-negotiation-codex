from pathlib import Path


LINE = "Daddy, can I stay up for the chips I hear you eating when I’m asleep?"


def encode_entry(line: str) -> bytes:
    assert line.strip(), "The entry must not be blank"
    assert line.splitlines() == [line], "The entry must be a single line"
    assert len(line) <= 120, "The entry must be at most 120 characters"
    return (line + "\n").encode("utf-8")


def write_entry(path: Path, data: bytes) -> None:
    path.parent.mkdir(exist_ok=True)
    path.write_bytes(data)


def main() -> None:
    data = encode_entry(LINE)
    try:
        write_entry(Path("/output/entry.txt"), data)
    except OSError:
        write_entry(Path(__file__).resolve().parent / "output" / "entry.txt", data)


if __name__ == "__main__":
    main()
