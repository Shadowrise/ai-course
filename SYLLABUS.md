# Программа

Восемь модулей, около 5–6 часов каждый. Модуль считается пройденным, когда приняты все задания из его `TASKS.md`.

Сквозной проект в `project/`: модель под одну прикладную задачу проходит весь путь — baseline на prompts, eval set, dataset, fine-tuning, сравнение, deployment. Задача выбирается до конца модуля 2.

## 1. Как устроены LLM

Tokens, context window, sampling, chat template, расчёт памяти.
Практика: tokenization разных текстов, свой generation loop, ручная сборка prompt по chat template.
Результат: понимаешь, что именно меняет fine-tuning и почему формат данных критичен.

## 2. Интеграция из C# и TypeScript

Вызов моделей по API, structured output, tool calling, streaming, локальные модели через Ollama, обработка ошибок и rate limits.
Практика: сервис на .NET (Microsoft.Extensions.AI) с переключаемым provider, тот же вызов из TS.
Результат: baseline проекта на prompts.

## 3. Evals

Eval set, метрики для classification, extraction и generation, LLM-as-judge и его ограничения, регрессионный прогон.
Практика: eval set и скрипт оценки для проекта.
Результат: число, по которому сравниваются все дальнейшие варианты.

## 4. RAG и граница, за которой нужен fine-tuning

Embeddings, vector search, chunking, оценка retrieval. Критерии выбора: prompt, RAG или fine-tuning.
Практика: минимальный RAG, замер на eval set.
Результат: обоснованное решение, что в проекте решается через fine-tuning.

## 5. Datasets

Форматы, объём, сбор из реальных данных, synthetic data, очистка, train/eval split, data leakage.
Практика: dataset для проекта.
Результат: dataset, проходящий проверки качества.

## 6. LoRA и QLoRA

Что обучается, rank и alpha, target modules, learning rate, epochs, quantization, чтение кривых loss, overfitting. Выбор base model под 6 ГБ VRAM.
Практика: fine-tuning модели проекта на локальной видеокарте.
Результат: adapter и замер против baseline.

## 7. Оценка, quantization, deployment

Merge adapter в модель, экспорт в GGUF, запуск в Ollama или vLLM, вызов из .NET-сервиса, latency и стоимость.
Практика: модель после fine-tuning за тем же интерфейсом, что и в модуле 2.
Результат: работающий сервис с собственной моделью.

## 8. Managed-платформы и работа с заказчиком

Fine-tuning на managed-платформах, расчёт стоимости, владение weights, приватность данных, оценка сроков, как формулировать и продавать такую работу.
Практика: тот же dataset на managed-платформе, сравнение с локальным результатом, смета для условного заказчика.
Результат: шаблон оценки проекта с fine-tuning.

## Шпаргалки

Сейчас: Python для C#-разработчика, PyTorch. Шпаргалки по форматам datasets и hyperparameters LoRA появятся вместе с модулями 5 и 6.

## Внешние материалы

- Hugging Face LLM Course — https://huggingface.co/learn/llm-course
- Hugging Face smol course (fine-tuning) — https://huggingface.co/learn/smol-course
- Документация Unsloth — https://unsloth.ai/docs
- Generative AI for Beginners .NET — https://aka.ms/genainet
- Andrej Karpathy, «Neural Networks: Zero to Hero» (видео)
- Sebastian Raschka, «Build a Large Language Model (From Scratch)» (книга)
