from __future__ import annotations

from dataclasses import dataclass

QUESTIONS: dict[int, dict] = {
    1: {
        "stem": (
            "Que fornecedor é utilizado pelo MongoDB Search na funcionalidade autoEmbed "
            "para gerar automaticamente embeddings de texto dos documentos na base de dados?"
        ),
        "options": {
            "A": "OpenAI",
            "B": "Voyage AI",
            "C": "Hugging Face",
            "D": "AWS Bedrock",
        },
        "correct": "B",
    },
    2: {
        "stem": (
            "Ao definir um índice vectorSearch no MongoDB, que valor deve ser atribuído "
            "ao campo fields.quantization para que cada dimensão ocupe exatamente "
            "um byte de memória?"
        ),
        "options": {
            "A": 'scalar',
            "B": 'binary',
            "C": 'int8',
            "D": 'uint8',
        },
        "correct": "A",
    },
    3: {
        "stem": (
            "Numa pipeline de agregação do MongoDB, que etapa, atualmente em "
            "pré-visualização pública, permite invocar um reranker da Voyage AI "
            "diretamente numa consulta?"
        ),
        "options": {
            "A": "$rankFusion",
            "B": "$voyage",
            "C": "$scoreFusion",
            "D": "$rerank",
        },
        "correct": "D",
    },
}


@dataclass(frozen=True)
class Question:
    number: int
    prompt: str
    stem: str
    options: dict[str, str]
    correct: str


def _prompt(stem: str, options: dict[str, str]) -> str:
    lines = [stem, "", "Opções:"]
    lines.extend(f"- {letter}) {options[letter]}" for letter in ("A", "B", "C", "D"))
    return "\n".join(lines)


def load_questions() -> list[Question]:
    return [
        Question(
            number=number,
            prompt=_prompt(entry["stem"], entry["options"]),
            stem=entry["stem"],
            options=entry["options"],
            correct=entry["correct"],
        )
        for number, entry in QUESTIONS.items()
    ]
