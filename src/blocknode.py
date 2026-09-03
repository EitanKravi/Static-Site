from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def markdown_to_blocks(markdown: str) -> list[str]:
    # Take a Markdown string and convert it into text blocks, so they can be processed.

    # Split by double newlines representing blank lines between blocks
    split_markdown: list[str] = markdown.split("\n\n")
    blocks: list[str] = []

    for markdown_block in split_markdown:
        # Strip leading and trailing whitespace/newlines
        block = markdown_block.strip()

        # Ignore empty blocks resulting from extra blank lines
        if block != "":
            blocks.append(block)

    return blocks


def block_to_block_type(block: str) -> BlockType:
    lines: list[str] = block.split("\n")

    # Chack if block starts with  1-6 # characters, followed by a space and then the heading text
    if block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING

    # Chack if block starts with ```\n and end with ```
    elif block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE

    # Check if each line starts with >
    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE


    # Check if each line starts with - and followed by a space
    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    """
    Check if each line starts with number followed by a . character and a space
    (The number must start at 1 and increment by 1 for each line)
    """
    if all(line.startswith(f"{i}. ") for i, line in enumerate(lines, start=1)):
        return BlockType.ORDERED_LIST

    # the block is a normal paragraph because he isn't one of the special types.
    return BlockType.PARAGRAPH


