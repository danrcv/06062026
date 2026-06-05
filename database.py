from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from typing import Optional
import os

from models import Base, User, Book, PickupPoint, Order

DATABASE_URL = "sqlite:///bookstore.db"


class Database:
    _instance = None
    _engine = None
    _session_factory = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Database, cls).__new__(cls)
            cls._instance._initialize()
        return cls._instance

    def _initialize(self):
        """Инициализация базы данных"""
        self._engine = create_engine(DATABASE_URL, echo=False)
        self._session_factory = sessionmaker(bind=self._engine)
        self._create_tables()

    def _create_tables(self):
        """Создание всех таблиц"""
        Base.metadata.create_all(self._engine)

    def get_session(self) -> Session:
        """Получение сессии для работы с БД"""
        return self._session_factory()

    def get_engine(self):
        return self._engine


# Глобальный экземпляр базы данных
db = Database()


def get_session():
    return db.get_session()


def init_db():
    """Инициализация БД (создание таблиц)"""
    db._create_tables()


def close_db():
    """Закрытие соединения с БД"""
    if db._engine:
        db._engine.dispose()