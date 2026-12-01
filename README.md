# Petstore API Tests — КТ №3

Автотесты для демонстрационного API Petstore.
Проверяют базовые CRUD-операции над сущностями **user** и **store**.

Petstore запускается локально в Docker — это избавляет от блокировок
публичного демо-сервера `petstore.swagger.io` (он периодически отдаёт
`403 Forbidden` на любые запросы).

## Структура проекта

```
Test-kt03/
├── venv/                 # виртуальное окружение Python
└── petstore_tests/
    ├── base_client.py    # базовый класс для HTTP-запросов
    ├── test_user.py      # 4 теста для сущности user
    └── test_store.py     # 4 теста для сущности store
```

## Шаг 1. Запуск Petstore в Docker

Нужен установленный Docker Desktop. После установки запустить его
и дождаться, пока Docker начнёт работать в фоне.

В обычном терминале (не в venv) выполнить:

```bash
docker run --name petstore-local -d -p 8080:8080 swaggerapi/petstore3:unstable
```

Команда:
- `--name petstore-local` — имя контейнера, чтобы потом было удобно управлять;
- `-d` — запустить в фоне;
- `-p 8080:8080` — пробросить порт контейнера на `localhost:8080`;
- `swaggerapi/petstore3:unstable` — официальный образ Petstore v3.

Проверить, что сервер поднялся:

```bash
curl http://localhost:8080/api/v3/openapi.json
```

Если в ответ пришёл JSON со спецификацией — всё готово.

Полезные команды на будущее:

```bash
docker ps                       # список запущенных контейнеров
docker stop petstore-local      # остановить
docker start petstore-local     # запустить снова
docker rm -f petstore-local     # удалить контейнер (если нужно пересоздать)
```

## Шаг 2. Установка Python-зависимостей

Из папки `Test-kt03`:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install requests pytest
```

## Как устроен код

### `base_client.py` — базовый класс

Класс `APIClient` инкапсулирует работу с HTTP. В нём хранится `base_url`
(по умолчанию — локальный Petstore в Docker) и есть четыре метода:
`get`, `post`, `put`, `delete`. Каждый метод добавляет к `base_url`
нужный эндпоинт и вызывает соответствующую функцию библиотеки `requests`.

```python
class APIClient:
    def __init__(self, base_url="http://localhost:8080/api/v3"):
        self.base_url = base_url
    ...
```

Пример использования в тестах:

```python
client = APIClient()
client.get("/user/username")             # GET http://localhost:8080/api/v3/user/username
client.post("/store/order", json=payload)
```

Это избавляет тесты от дублирования кода — во всех тестах один клиент,
а не «сырые» вызовы `requests.*`.

### `test_user.py` — тесты для user

Четыре теста, покрывающие жизненный цикл пользователя:

1. `test_create_user` — создание (`POST /user`)
2. `test_get_user` — получение по username (`GET /user/{username}`)
3. `test_update_user` — обновление (`PUT /user/{username}`)
4. `test_delete_user` — удаление (`DELETE /user/{username}`)

Тесты идут в таком порядке намеренно: удаление — последним, чтобы
не сломать предыдущие проверки.

### `test_store.py` — тесты для store

Четыре теста для заказов:

1. `test_place_order` — размещение заказа (`POST /store/order`)
2. `test_get_order_by_id` — получение заказа (`GET /store/order/{id}`)
3. `test_get_inventory` — получение инвентаря (`GET /store/inventory`)
4. `test_delete_order` — удаление заказа (`DELETE /store/order/{id}`)

Каждый тест проверяет, что сервер вернул статус **200** и корректные
данные в теле ответа.

## Шаг 3. Запуск тестов

Из папки `petstore_tests`:

```powershell
pytest -v
```

Ожидаемый результат:

```
test_store.py::test_place_order PASSED
test_store.py::test_get_order_by_id PASSED
test_store.py::test_get_inventory PASSED
test_store.py::test_delete_order PASSED
test_user.py::test_create_user PASSED
test_user.py::test_get_user PASSED
test_user.py::test_update_user PASSED
test_user.py::test_delete_user PASSED

8 passed in X.XXs
```

Полезные ключи pytest:

- `-v` — подробный вывод (имя каждого теста и результат);
- `--collect-only -v` — показать найденные тесты, не запуская их;
- `-k store` — запустить только тесты, в имени которых есть «store».