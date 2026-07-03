"""Learner tests for the evaluation methodology helpers.

Per the integration guide, write at least 3 substantive tests against the
scorer helpers in `lib/`. At least 1 assertion per test. The autograder
enforces the structure via AST.
"""


def test_ner_scorer_handles_perfect_match():
    """compute_micro_f1 returns (1.0, 1.0, 1.0) on identical predictions and gold."""
    from lib import ner_scorer

    gold = {
        "d1": [{"entity_text": "Acme", "entity_label": "ORG"}],
        "d2": [{"entity_text": "Jane", "entity_label": "PER"}],
        "d3": [{"entity_text": "Boston", "entity_label": "LOC"}],
    }
    precision, recall, f1 = ner_scorer.compute_micro_f1(gold, gold)

    assert precision == 1.0
    assert recall == 1.0
    assert f1 == 1.0


def test_ner_scorer_handles_disjoint_predictions():
    """compute_micro_f1 returns 0.0 when predictions and gold are disjoint."""
    from lib import ner_scorer

    predictions = {
        "d1": [{"entity_text": "WrongCo", "entity_label": "ORG"}],
        "d2": [{"entity_text": "Wrong Person", "entity_label": "PER"}],
        "d3": [{"entity_text": "Paris", "entity_label": "LOC"}],
    }
    gold = {
        "d1": [{"entity_text": "Acme", "entity_label": "ORG"}],
        "d2": [{"entity_text": "Jane", "entity_label": "PER"}],
        "d3": [{"entity_text": "Boston", "entity_label": "LOC"}],
    }
    _, _, f1 = ner_scorer.compute_micro_f1(predictions, gold)

    assert f1 == 0.0


def test_cypher_normalizer_collapses_whitespace():
    """normalize_cypher collapses runs of whitespace to a single space."""
    from lib import cypher_normalizer

    raw = "match   (n)\n where  n.name = 'Ada'   return  n"
    normalized = cypher_normalizer.normalize_cypher(raw)

    assert normalized == "MATCH (n) WHERE n.name = 'Ada' RETURN n"


def test_grounding_scorer_excludes_declines():
    """is_decline returns True for the canonical decline string only."""
    from lib import grounding_scorer

    answered = [{"answer": "Supported answer", "citations": [{"chunk_id": "c1"}]}] * 10
    declined = [{"answer": grounding_scorer.DECLINE_STRING, "citations": []}] * 5
    denominator = sum(
        1 for response in answered + declined
        if not grounding_scorer.is_decline(response)
    )

    assert denominator == 10
    assert grounding_scorer.is_decline({"answer": grounding_scorer.DECLINE_STRING})
    assert not grounding_scorer.is_decline({"answer": "Hello"})
