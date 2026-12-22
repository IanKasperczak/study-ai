from app.processors.structure import Heading
from app.services.rag_service import rag_service
from app.services.topic_service import build_topics_for_document


def test_every_section_covered_by_one_chunk_gets_it():
    text = "# Tema\n\n## A\n\ntexto a\n\n## B\n\ntexto b\n"
    headings = [
        Heading(title="Tema", level=1, offset=text.index("# Tema")),
        Heading(title="A", level=2, offset=text.index("## A")),
        Heading(title="B", level=2, offset=text.index("## B")),
    ]
    topics = build_topics_for_document("d", "d.md", text, headings, [(0, text)], ["c1"])

    assert [topic.chunk_ids for topic in topics] == [["c1"], ["c1"], ["c1"]]


def test_empty_subtopic_falls_back_to_its_parent():
    project = {
        "chunks": [{"id": "c1"}, {"id": "c2"}],
        "topics": [
            {"id": "t1", "chunk_ids": ["c2"]},
            {"id": "t2", "parent_id": "t1", "chunk_ids": []},
        ],
    }

    assert rag_service.get_chunks_for_topics(project, ["t2"]) == [{"id": "c2"}]
