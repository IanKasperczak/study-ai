"""Runs only against a disposable database: set TEST_DATABASE_URL."""
import os
from uuid import uuid4

import pytest

from app.services.quiz_store import PostgresQuizStore
from app.services.study_store import PostgresStudyStore

URL = os.getenv("TEST_DATABASE_URL")
pytestmark = pytest.mark.skipif(not URL, reason="TEST_DATABASE_URL not set")


def test_project_round_trip():
    store = PostgresStudyStore(URL)
    project_id = uuid4().hex
    store.create_project(project_id)
    store.add_documents(project_id, [{"id": "d1", "filename": "a\x00.md"}])

    assert store.get_project(project_id)["documents"][0]["filename"] == "a\x00.md"
    assert store.remove_document(project_id, "d1")["documents"] == []


def test_quiz_attempt_round_trip():
    store = PostgresQuizStore(URL)
    user_id = uuid4().hex
    saved = store.record_attempt(user_id, "p1", "t1", 1, 1, [{"question": "q"}], [0])

    assert store.list_attempts(user_id, "p1") == [saved]
    assert store.delete_attempt(user_id, saved["id"]) is True
