# -*- coding: utf-8 -*-
"""Настройки подключения к PostgreSQL. Измените DB_PASSWORD на свой пароль пользователя postgres.
Любое значение можно переопределить переменной окружения (PML_DB_HOST, PML_DB_PASSWORD и т. д.)."""
import os

DB_HOST = os.environ.get('PML_DB_HOST', 'localhost')
DB_PORT = os.environ.get('PML_DB_PORT', '5432')
DB_NAME = os.environ.get('PML_DB_NAME', 'pml')
DB_USER = os.environ.get('PML_DB_USER', 'postgres')
DB_PASSWORD = os.environ.get('PML_DB_PASSWORD', '123456789')
DB_SCHEMA = 'pml'

SECRET_KEY = os.environ.get('PML_SECRET_KEY', 'pml-dev-secret-change-me')
FREE_TUTOR_LIMIT = 3     # только для отображения; реальный лимит проверяет триггер trg_tutor_limit


def dsn():
    return 'host=%s port=%s dbname=%s user=%s password=%s' % (DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD)
