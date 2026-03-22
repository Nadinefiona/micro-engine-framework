from __future__ import annotations

from micro_engine.orm import BaseModel, Field


class User(BaseModel):
    __table__ = "user"

    id = Field("INTEGER")
    username = Field("TEXT")
    password = Field("TEXT")


class Snippet(BaseModel):
    __table__ = "snippet"

    id = Field("INTEGER")
    user_id = Field("INTEGER")
    content = Field("TEXT")
    is_public = Field("INTEGER")


class APIKey(BaseModel):
    __table__ = "api_key"

    id = Field("INTEGER")
    user_id = Field("INTEGER")
    key = Field("TEXT")


class RequestLog(BaseModel):
    __table__ = "request_log"

    id = Field("INTEGER")
    path = Field("TEXT")
    method = Field("TEXT")
    time_taken = Field("REAL")
    status_code = Field("INTEGER")
