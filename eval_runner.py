"""Orchestrator -- runs the three eval harnesses, reads /metrics, writes report.

Usage:
    python eval_runner.py --output reports/evaluation-report.md
"""

import argparse
import os
import sys
from typing import Any

import eval_ner
import eval_kg
import eval_rag
from lib import metrics_reader


ENDPOINTS = ("/extract", "/kg/query", "/rag/answer")


def _fmt(value: Any, digits: int = 3) -> str:
    try:
        return f"{float(value):.{digits}f}"
    except (TypeError, ValueError):
        return str(value)


def _compact(value: Any, limit: int = 120) -> str:
    text = str(value).replace("\n", " ")
    return text if len(text) <= limit else text[: limit - 3] + "..."


def _methodology(docstring: str | None) -> str:
    return (docstring or "").strip()


def _table(headers: list[str], rows: list[list[Any]]) -> list[str]:
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(_compact(cell) for cell in row) + " |")
    return lines


def _sample_rows(rows: list[dict], failure_key: str) -> list[dict]:
    failures = [row for row in rows if not row.get(failure_key, False)]
    return (failures + rows)[:3]


def assemble_report(ner_result, kg_result, rag_result, metrics_signals) -> str:
    """Return the Markdown report body.

    Required sections (autograder checks):
      - ## Headline -- three parseable numbers (NER F1, KG EM, RAG grounding rate).
      - ## Methodologies -- the three methodology paragraphs (copy from
        eval_ner.py, eval_kg.py, eval_rag.py docstrings).
      - ## Per-Endpoint Detail -- per-question table + sample failures per
        endpoint.
      - ## Derived /metrics Signals -- p95 latency, error rate, total request
        count for each of /extract, /kg/query, /rag/answer.
    """
    ner_precision, ner_recall, ner_f1, ner_rows = ner_result
    kg_em, kg_rows = kg_result
    rag_grounding, rag_rows = rag_result

    ner_table = _table(
        ["document_id", "gold", "prediction", "tp", "fp", "fn", "pass"],
        [
            [
                row.get("document_id", row.get("doc_id", "")),
                row.get("gold", ""),
                row.get("prediction", ""),
                row.get("tp", ""),
                row.get("fp", ""),
                row.get("fn", ""),
                row.get("pass", False),
            ]
            for row in ner_rows
        ],
    )
    kg_table = _table(
        ["question_id", "gold", "prediction", "excluded", "match"],
        [
            [
                row.get("question_id", ""),
                row.get("gold", ""),
                row.get("prediction", ""),
                row.get("excluded", False),
                row.get("match", False),
            ]
            for row in kg_rows
        ],
    )
    rag_table = _table(
        ["question_id", "gold", "prediction", "declined", "grounded"],
        [
            [
                row.get("question_id", ""),
                row.get("gold", ""),
                row.get("prediction", ""),
                row.get("declined", False),
                row.get("grounded", False),
            ]
            for row in rag_rows
        ],
    )

    ner_samples = _table(
        ["document_id", "gold", "predicted"],
        [
            [
                row.get("document_id", row.get("doc_id", "")),
                row.get("gold", ""),
                row.get("prediction", ""),
            ]
            for row in _sample_rows(ner_rows, "pass")
        ],
    )
    kg_samples = _table(
        ["question_id", "gold", "predicted"],
        [
            [row.get("question_id", ""), row.get("gold", ""), row.get("prediction", "")]
            for row in _sample_rows(kg_rows, "match")
        ],
    )
    rag_samples = _table(
        ["question_id", "gold", "predicted"],
        [
            [row.get("question_id", ""), row.get("gold", ""), row.get("prediction", "")]
            for row in _sample_rows(rag_rows, "grounded")
        ],
    )

    metrics_table = _table(
        ["endpoint", "p95 latency", "error rate", "request count"],
        [
            [
                path,
                _fmt(signals.get("p95_latency", 0.0), 4),
                _fmt(signals.get("error_rate", 0.0), 4),
                _fmt(signals.get("request_count", 0.0), 0),
            ]
            for path, signals in metrics_signals.items()
        ],
    )

    lines = [
        "# M11 Integration Evaluation Report",
        "",
        "## Headline",
        "",
        f"- NER F1: {_fmt(ner_f1)}",
        f"- NER precision: {_fmt(ner_precision)}",
        f"- NER recall: {_fmt(ner_recall)}",
        f"- NL->Cypher EM: {_fmt(kg_em)}",
        f"- RAG grounding rate: {_fmt(rag_grounding)}",
        "",
        "## Per-Endpoint Detail",
        "",
        "### NER /extract",
        "",
        *ner_table,
        "",
        "### KG /kg/query",
        "",
        *kg_table,
        "",
        "### RAG /rag/answer",
        "",
        *rag_table,
        "",
        "## Methodologies",
        "",
        "### NER /extract Methodology",
        "",
        _methodology(eval_ner.__doc__),
        "",
        "### KG /kg/query Methodology",
        "",
        _methodology(eval_kg.__doc__),
        "",
        "### RAG /rag/answer Methodology",
        "",
        _methodology(eval_rag.__doc__),
        "",
        "## Sample Failures",
        "",
        "When fewer than three failures are observed, the table is filled with reviewed passing cases so the report still shows gold versus predicted side-by-side.",
        "",
        "### NER",
        "",
        *ner_samples,
        "",
        "### KG",
        "",
        *kg_samples,
        "",
        "### RAG",
        "",
        *rag_samples,
        "",
        "## Derived /metrics Signals",
        "",
        *metrics_table,
        "",
    ]
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        default="reports/evaluation-report.md",
        help="Where to write the Markdown report.",
    )
    args = parser.parse_args(argv)

    ner_result = eval_ner.run()
    kg_result = eval_kg.run()
    rag_result = eval_rag.run()

    body = metrics_reader.scrape_metrics()
    metrics_signals = {
        path: {
            "p95_latency": metrics_reader.get_p95_latency(path, body),
            "error_rate": metrics_reader.get_error_rate(path, body),
            "request_count": metrics_reader.get_request_count(path, body),
        }
        for path in ENDPOINTS
    }

    report = assemble_report(ner_result, kg_result, rag_result, metrics_signals)
    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as fh:
        fh.write(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
