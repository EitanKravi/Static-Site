def extract_titles(markdown: str) -> str:
    if markdown.startswith("# "):
        return markdown[2:].strip()
    else:
        raise TypeError("Markdown must contain an H1 title starting with '# '")
