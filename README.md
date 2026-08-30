# Sprint_5

UI-тесты Selenium для тестового сайта «Доска объявлений»:
https://qa-desk.education-services.ru/

Покрытые сценарии:

- регистрация пользователя;
- регистрация с некорректным email;
- регистрация уже существующего пользователя;
- login пользователя;
- logout пользователя;
- создание объявления авторизованным пользователем.

## Установка

```bash
pip install -r requirements.txt
```

## Запуск

```bash
pytest
```

По умолчанию тесты запускаются в Google Chrome. Для headless-режима:

```bash
HEADLESS=1 pytest
```
