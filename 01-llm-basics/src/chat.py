from common import load

MESSAGES = [
    {"role": "system", "content": "You are a concise assistant."},
    {"role": "user", "content": "Name three primary colors."},
]


def main() -> None:
    tokenizer, model = load()
    raise NotImplementedError


if __name__ == "__main__":
    main()
