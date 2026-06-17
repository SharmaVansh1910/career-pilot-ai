import re


def clean_generated_text(text: str) -> str:
    replacements = {
        "—": "-",
        "–": "-",
        "•": "-",
        "▪": "-",
        "→": "->",
        "“": '"',
        "”": '"',
        "‘": "'",
        "’": "'",
        "\u00A0": " ",
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    # Remove excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()