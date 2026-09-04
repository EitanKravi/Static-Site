import unittest
from blocknode import BlockType, block_to_block_type, markdown_to_blocks

class TestMarkdownBlocks(unittest.TestCase):
    # test markdown_to_blocks code
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
    """
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    # end test markdown_to_blocks code

    # test block_to_block_type code
    def test_heading(self):
        block = "```\nThis is a code\n```"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)

    def test_heading(self):
        block = "### This is a heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)

    def test_paragraph(self):
        block = "This is just a normal paragraph of text."
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_ordered_list(self):
        block = "1. First\n2. Second\n3. Third"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)

    def test_quote_list(self):
        block = ("> The important thing is not to stop questioning."
                 " Curiosity has its own reason for existence."
                 "\n>good"
                 "\n>Now I am become Death, the destroyer of worlds")
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_unordered_list(self):
        block = "- good morning\n- world today it a day\n- good"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)

    # end test block_to_block_type code

if __name__ == "__main__":
    unittest.main()
