# PyTorch: минимум для курса

Тензор — многомерный массив с тремя свойствами: `shape`, `dtype`, `device`. Операции между тензорами требуют одинакового `device`.

## Создание и перенос

```python
x = torch.tensor([[1, 2, 3]])
x.shape
x.dtype
x = x.to("cuda")
x = x.float()
x.tolist()
x.item()
```

`item()` работает только для тензора из одного элемента.

## Размерности в LLM

| Тензор | Форма |
|---|---|
| идентификаторы токенов | `[batch, seq_len]` |
| логиты модели | `[batch, seq_len, vocab_size]` |
| логиты следующего токена | `logits[:, -1, :]` → `[batch, vocab_size]` |

Большинство ошибок — несовпадение форм. Печатай `shape` на каждом шаге, пока не привыкнешь.

## Операции для генерации

```python
probs = torch.softmax(logits, dim=-1)
token = torch.argmax(logits, dim=-1, keepdim=True)
values, indices = torch.topk(logits, k=50, dim=-1)
sorted_probs, sorted_idx = torch.sort(probs, descending=True, dim=-1)
cumulative = torch.cumsum(sorted_probs, dim=-1)
token = torch.multinomial(probs, num_samples=1)
ids = torch.cat([ids, token], dim=-1)
logits = logits.masked_fill(mask, float("-inf"))
```

`dim=-1` — последняя размерность, в нашем случае словарь.

## Инференс

```python
model.eval()
with torch.no_grad():
    logits = model(input_ids).logits
```

`no_grad` отключает запись графа вычислений для градиентов: меньше памяти, быстрее. `eval()` переключает слои вроде dropout в режим инференса.

## Память GPU

```python
torch.cuda.reset_peak_memory_stats()
torch.cuda.memory_allocated()
torch.cuda.max_memory_allocated()
torch.cuda.empty_cache()
```

Значения в байтах. `nvidia-smi` показывает больше, потому что PyTorch держит кэш аллокатора.

| dtype | байт на параметр |
|---|---|
| `float32` | 4 |
| `float16`, `bfloat16` | 2 |
| 8-bit | 1 |
| 4-bit | ≈ 0.5–0.7 с учётом служебных данных |

## Шаг обучения

Понадобится с модуля 6, сейчас достаточно узнавать структуру.

```python
model.train()
for batch in loader:
    loss = model(**batch).loss
    loss.backward()
    optimizer.step()
    optimizer.zero_grad()
```

`backward()` считает градиенты loss по обучаемым параметрам, `step()` сдвигает параметры, `zero_grad()` обнуляет накопленные градиенты.
