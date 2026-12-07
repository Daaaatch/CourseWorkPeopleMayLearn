# PeopleMayLearn — веб-приложение (проектно-конструкторская часть)

Платформа подготовки к ОГЭ и ЕГЭ: тренажёр с автопроверкой, прогресс и очки, кабинет репетитора, подписки и комиссия.
Стек: Python 3 + Flask, база данных PostgreSQL 16 (бизнес-правила — в триггерах и функциях БД).

## Установка (Windows)

1. Установите PostgreSQL (Server + Command Line Tools), запомните пароль пользователя `postgres`.
2. Установите Python 3.9+ с python.org (отметьте «Add python.exe to PATH»).
3. Распакуйте проект, например в `N:\forPsql\pml_app`, откройте в этой папке командную строку (cmd).
4. Зависимости:
   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```
5. База данных. Запустите **SQL Shell (psql)** и выполните (пути поправьте под свою папку, слеши — прямые):
   ```
   CREATE DATABASE pml;
   \c pml
   \encoding UTF8
   \i N:/forPsql/pml_app/sql/01_schema.sql
   \i N:/forPsql/pml_app/sql/02_logic.sql
   \i N:/forPsql/pml_app/sql/03_seed.sql
   \i N:/forPsql/pml_app/sql/05_demo_users.sql
   ```
   Если база `pml` уже есть и в ней выполнялись демо-сценарии (04_demo.sql), достаточно повторить четыре строки `\i` — схема пересоздаётся.
6. Откройте `config.py` и впишите свой пароль в `DB_PASSWORD`.

## Запуск

```
venv\Scripts\activate
python run.py
```
Откройте http://127.0.0.1:5000. Остановка — Ctrl+C.

## Тестовые пользователи (пароль у всех `demo123`)

| Роль | Вход |
|---|---|
| Администратор | admin@peoplemaylearn.test |
| Репетитор, тариф Pro | tutor1@peoplemaylearn.test |
| Репетитор, бесплатный (3 ученика) | tutor2@peoplemaylearn.test |
| Ученики репетитора 1 | ivanov@…, makarova@…, orlov@… (@peoplemaylearn.test) |
| Ученик без Premium | volkov@peoplemaylearn.test |
| Ученик с Premium | krylova@peoplemaylearn.test |

## Автотесты (PostgreSQL не нужен)

```
python -m unittest discover -s tests -t . -v
```
Ожидаемый результат: `Ran 31 tests ... OK`. Тесты используют тестовый двойник БД на SQLite (`tools/sqlite_emulator.py`),
который повторяет схему и триггеры PostgreSQL. Для запуска нужен только установленный Flask.

## Резервная копия

```
pg_dump -U postgres -d pml -n pml -f pml_backup.sql
```

## Типовые проблемы

- *Ошибка подключения* — не запущена служба PostgreSQL или неверный пароль в `config.py`.
- *relation … does not exist* — не загружены скрипты 01 и 02.
- *Не входит под тестовым пользователем* — не выполнен `05_demo_users.sql`.
- *Кракозябры в psql* — выполните `\encoding UTF8` (на данные в БД не влияет).
