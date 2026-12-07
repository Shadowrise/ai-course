# Python для C#-разработчика

## Инструменты

| .NET | Python |
|---|---|
| `.csproj`, NuGet | `pyproject.toml`, uv |
| `dotnet restore` | `uv sync` |
| `dotnet add package X` | `uv add X` |
| `dotnet run` | `uv run python script.py` |
| `bin/`, `obj/` | `.venv/`, `__pycache__/` |

## Типы и коллекции

| C# | Python |
|---|---|
| `List<int>` | `list[int]` |
| `Dictionary<string, int>` | `dict[str, int]` |
| `HashSet<T>` | `set[T]` |
| `(int, string)` | `tuple[int, str]` |
| `T?` | `T \| None` |
| `record Point(int X, int Y)` | `@dataclass(frozen=True) class Point` |
| `interface IFoo` | `class Foo(Protocol)` |
| `a[1..3]`, `a[^1]` | `a[1:3]`, `a[-1]` |
| `$"{x:F2}"` | `f"{x:.2f}"` |
| `x ?? y` | `x if x is not None else y` |

Type hints в runtime не проверяются: это подсказки для IDE и линтера. Написать `x: int = "hello"` Python разрешит и глазом не моргнёт.

## LINQ

| C# | Python |
|---|---|
| `xs.Where(p).Select(f).ToList()` | `[f(x) for x in xs if p(x)]` |
| `xs.ToDictionary(k, v)` | `{k(x): v(x) for x in xs}` |
| `xs.Any(p)`, `xs.All(p)` | `any(p(x) for x in xs)`, `all(...)` |
| `xs.First(p)` | `next(x for x in xs if p(x))` |
| `xs.OrderBy(k)` | `sorted(xs, key=k)` |
| `xs.Select((x, i) => ...)` | `for i, x in enumerate(xs)` |
| `xs.Zip(ys)` | `zip(xs, ys)` |
| `xs.Sum()`, `xs.Max()` | `sum(xs)`, `max(xs)` |
| `xs.GroupBy(k)` | `defaultdict(list)` + цикл |

Выражение в круглых скобках `(f(x) for x in xs)` — ленивый generator, аналог `IEnumerable<T>`. В квадратных — list comprehension, который считается сразу.

## Конструкции

```python
with open(path, encoding="utf-8") as f:
    text = f.read()

def batches(items: list[str], size: int):
    for i in range(0, len(items), size):
        yield items[i:i + size]

async def fetch_all(urls: list[str]) -> list[str]:
    return await asyncio.gather(*(fetch(u) for u in urls))

match message:
    case {"role": "user", "content": content}:
        handle(content)
    case _:
        skip()
```

| C# | Python |
|---|---|
| `using var x = ...` | `with ... as x:` |
| `yield return` | `yield` |
| `Task.WhenAll` | `asyncio.gather` |
| `Path.Combine(a, b)` | `Path(a) / b` |
| `JsonSerializer.Deserialize<T>` | `json.loads` (в `dict`), Pydantic для типизированных DTO |
| `static void Main` | `if __name__ == "__main__":` |

## Грабли

- Mutable default argument создаётся один раз: `def f(xs=[])` делит список между всеми вызовами. Пиши `xs: list | None = None`. На эти грабли наступал каждый, кто пришёл из C#.
- `/` всегда даёт `float`, целочисленное деление — `//`.
- `==` сравнивает значения, `is` — идентичность. С `None` используй `is`.
- Пустые `""`, `[]`, `{}`, `0` и `None` ложны в условиях (falsy).
- Closure в цикле захватывает переменную, а не значение — как в C# до версии 5.
- Потоки не дают параллелизма на CPU из-за GIL; тяжёлые вычисления идут внутри PyTorch и NumPy, которые GIL отпускают.
- Импорт файла исполняет его целиком, отсюда `if __name__ == "__main__":`.
