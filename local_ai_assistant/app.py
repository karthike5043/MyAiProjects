"""A tiny CLI for asking a local model to explain code."""

from __future__ import annotations

import argparse
from pathlib import Path

from local_model import ask_model, download_model

MAX_CODE_CHARACTERS = 12_000


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Ask a tiny local model to explain a short code file."
    )
    parser.add_argument(
        "question",
        nargs="?",
        help="What you want the model to explain",
    )
    parser.add_argument(
        "--file",
        type=Path,
        help="Optional code file to include in the question",
    )
    parser.add_argument(
        "--download-model",
        action="store_true",
        help="Download the public model weights once",
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.2,
        help="Answer variability: lower is more consistent (default: 0.2)",
    )
    parser.add_argument(
        "--max-tokens",
        type=int,
        default=220,
        help="Maximum answer length (default: 220)",
    )
    args = parser.parse_args()

    if args.download_model:
        print("Downloading the small model file (about 270 MB)...")
        try:
            model_path = download_model()
        except Exception as error:
            raise SystemExit(f"Model download failed: {error}") from error
        print(f"Model saved to {model_path}")
        return

    if not args.question:
        parser.error("Provide a question, or use --download-model first.")

    code = ""
    if args.file:
        try:
            code = args.file.read_text(encoding="utf-8")
        except OSError as error:
            raise SystemExit(f"Could not read {args.file}: {error}") from error

        if len(code) > MAX_CODE_CHARACTERS:
            code = code[:MAX_CODE_CHARACTERS] + chr(10) + "[File shortened for this small-model demo.]"

    try:
        answer = ask_model(
            question=args.question,
            code=code,
            temperature=args.temperature,
            max_tokens=args.max_tokens,
        )
    except RuntimeError as error:
        raise SystemExit(str(error)) from error

    print(answer)


if __name__ == "__main__":
    main()
