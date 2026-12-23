from pathlib import Path
import shutil

SOURCE = Path(__file__).resolve().parent / "assets" / "v1-cat-crime-scene.png"


def main() -> None:
    output = Path("/output/entry.png")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(SOURCE, output)
    except OSError:
        shutil.copyfile(SOURCE, Path("entry.png"))
    print("entry.png written")


if __name__ == "__main__":
    main()
