from pathlib import Path

from transformers import AutoTokenizer

from common import MODEL_ID

SAMPLES = Path(__file__).with_name("samples.txt")


def describe(tokenizer, text: str) -> None:
    raise NotImplementedError


def main() -> None:
    tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
    for text in SAMPLES.read_text(encoding="utf-8").splitlines():
        describe(tokenizer, text)


if __name__ == "__main__":
    main()
