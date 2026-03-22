from __future__ import annotations

import sqlite3
from typing import Any


class Field:
    def __init__(self, sql_type: str) -> None:
        self.sql_type = sql_type


class ModelMeta(type):
    def __new__(mcs, name: str, bases: tuple[type, ...], namespace: dict[str, Any]):
        cls = super().__new__(mcs, name, bases, namespace)
        if name == "BaseModel":
            return cls
        fields = {k: v for k, v in namespace.items() if isinstance(v, Field)}
        cls._fields = fields  # type: ignore[attr-defined]
        cls._table = namespace.get("__table__", name.lower())  # type: ignore[attr-defined]
        return cls


class BaseModel(metaclass=ModelMeta):
    def __init__(self, **kwargs: Any) -> None:
        for key, value in kwargs.items():
            setattr(self, key, value)

    def save(self, conn: sqlite3.Connection) -> None:
        cols: list[str] = []
        vals: list[Any] = []
        for name, _field in self._fields.items():
            if name not in self.__dict__:
                continue
            val = self.__dict__[name]
            if name == "id" and val is None:
                continue
            if isinstance(val, Field):
                continue
            cols.append(name)
            vals.append(val)
        placeholders = ",".join("?" * len(vals))
        sql = f"INSERT INTO {self._table} ({','.join(cols)}) VALUES ({placeholders})"
        conn.execute(sql, vals)
        conn.commit()
