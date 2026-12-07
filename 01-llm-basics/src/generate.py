import torch

from common import load

PROMPT = "The capital of France is"
MAX_NEW_TOKENS = 20


def next_token(logits: torch.Tensor, temperature: float, top_p: float) -> torch.Tensor:
    raise NotImplementedError


@torch.no_grad()
def generate(tokenizer, model, prompt: str, temperature: float = 0.0, top_p: float = 1.0) -> str:
    raise NotImplementedError


@torch.no_grad()
def reference(tokenizer, model, prompt: str) -> str:
    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    output = model.generate(**inputs, max_new_tokens=MAX_NEW_TOKENS, do_sample=False)
    return tokenizer.decode(output[0], skip_special_tokens=True)


def main() -> None:
    tokenizer, model = load()
    print(f"mine:      {generate(tokenizer, model, PROMPT)}")
    print(f"reference: {reference(tokenizer, model, PROMPT)}")


if __name__ == "__main__":
    main()
