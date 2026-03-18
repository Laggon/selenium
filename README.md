# Автоматизированные тесты

Сами тесты расположены в папке `tests`

Должен быть установлен Python

## Создание виртуального окружения

```sh
python -m venv .venv
```

```sh
.venv\Scripts\activate.ps1
```

> Разрешить выполнение скриптов: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

## Установка зависимостей

```sh
pip install -r requirements.txt
```

## Запуск тестов

```sh
pytest
```
