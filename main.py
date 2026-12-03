from pathlib import Path


def main() -> None:
    review = "Three stars: warm lap, gentle hands, but throws away perfectly good mice like we're rich."
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes(review.encode("utf-8"))


if __name__ == "__main__":
    main()
