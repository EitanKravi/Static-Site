from blocknode import markdown_to_blocks, block_to_block_type, BlockType
from htmlnode import ParentNode, LeafNode
from markdown_translator import text_to_textnodes
from textnode import text_node_to_html_node, TextNode, TextType



def text_to_children(text: str)-> list[LeafNode]:
    # get text and return the 'children' of the blocks (that contain the text)
    text_nodes = text_to_textnodes(text)
    children = []
    for node in text_nodes:
        html_node = text_node_to_html_node(node)
        children.append(html_node)

    return children



def paragraph_to_html_node(block: str) -> ParentNode:
    # get block turn to ParentNode of paragraph
    paragraph = block.replace("\n", " ")
    children = text_to_children(paragraph)
    return ParentNode("p", children)

def heading_to_html_node(block: str) -> ParentNode:
    # get block turn to ParentNode of heading
    level = 0
    for char in block:
        if char == "#":
            level += 1
        else:
            break
    text = block[level:].lstrip()
    children = text_to_children(text)
    return ParentNode(f"h{level}", children)

def code_to_html_node(block: str) -> ParentNode:
    # get block turn to ParentNode of pre that the child is code
    text = block[4:-3].lstrip("\n") # strip ``` at start, ``` at end
    code_text_node = TextNode(text, TextType.CODE)
    child = text_node_to_html_node(code_text_node)
    return ParentNode("pre", [child])

def quote_to_html_node(block: str) -> ParentNode:
    # get block turn to ParentNode of quote
    lines: list[str] = block.split("\n")
    new_lines: list[str] = []

    for line in lines:
        line_text = line.lstrip(">").lstrip()
        new_lines.append(line_text)

    content = " ".join(new_lines)
    children = text_to_children(content)
    return ParentNode("blockquote", children)

def block_to_html_unorder_list(block: str) -> ParentNode:
    # get block turn to list of ParentNode that are unorder list
    lines: list[str] = block.split("\n")
    html_unorder_list: list[str] = []

    for line in lines:
        line_text = line[2:]
        children = text_to_children(line_text)
        html_unorder_list.append(ParentNode("li", children))

    return ParentNode("ul", html_unorder_list)

def block_to_html_order_list(block: str) -> ParentNode:
    # get block turn to list of ParentNode that are order list
    lines: list[str] = block.split("\n")
    html_order_list: list[str] = []

    for line in lines:
        line_text = line.split(". ", 1)[1]
        children = text_to_children(line_text)
        html_order_list.append(ParentNode("li", children))

    return ParentNode("ol", html_order_list)



def markdown_to_html_node(markdown: str) -> ParentNode:
    blocks = markdown_to_blocks(markdown)
    html_node_list: list[ParentNode] = []
    for block in blocks:
        # get block type
        block_type = block_to_block_type(block)

        match block_type:
            case BlockType.PARAGRAPH:
                html_node_list.append(paragraph_to_html_node(block))

            case BlockType.HEADING:
                html_node_list.append(heading_to_html_node(block))

            case BlockType.CODE:
                html_node_list.append(code_to_html_node(block))

            case BlockType.QUOTE:
                html_node_list.append(quote_to_html_node(block))

            case BlockType.UNORDERED_LIST:
                html_node_list.append(block_to_html_unorder_list(block))

            case BlockType.ORDERED_LIST:
                html_node_list.append(block_to_html_order_list(block))

            case _:
                raise TypeError(f"Unknown block type {block_type}")

    return ParentNode("div", html_node_list)
