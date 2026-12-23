from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "assets" / "v1-cat-crime-scene.png"


def main() -> None:
    data = SOURCE.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n") or len(data) > 1024 * 1024:
        raise ValueError("entry must be a PNG of at most 1 MiB")
    for output in (Path("/output/entry.png"), Path("entry.png")):
        try:
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_bytes(data)
        except OSError:
            continue
    print("entry.png written")


if __name__ == "__main__":
    main()
