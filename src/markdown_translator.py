from textnode import TextNode, TextType
import re


def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    # take a list of TextNode and split the text of TextNode for text and the  new type with the delimiter
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        sections: list[str] = node.text.split(delimiter)

        if len(sections) % 2 == 0:
            raise ValueError(f"In {node.text} there is an odd number (or none) of {delimiter}")

        for i in range(len(sections)):
            if sections[i] == "":
                continue

            if i % 2 == 1:
                new_nodes.append(TextNode(sections[i], text_type))
            else:
                new_nodes.append(TextNode(sections[i], TextType.TEXT))

    return new_nodes



def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    # return the ![alt text](url) in tuples of (alt text, url)
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)


def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    # return the [anchor text](url) in tuples of (anchor text, url)
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)



def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    # take a list of TextNode and put the images
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        images: list[tuple[str, str]] = extract_markdown_images(node.text)

        if len(images) == 0:
            new_nodes.append(node)
            continue

        remaining_text = node.text
        for image_alt, image_link in images:
            add_section, remaining_text = remaining_text.split(f"![{image_alt}]({image_link})", 1)
            if add_section != "":
                new_nodes.append(TextNode(add_section, TextType.TEXT))
            new_nodes.append(TextNode(image_alt, TextType.IMAGE, image_link))

        if remaining_text != "":
            new_nodes.append(TextNode(remaining_text, TextType.TEXT))

    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    # take a list of TextNode and put the links
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue


        links: list[tuple[str, str]] = extract_markdown_links(node.text)

        if len(links) == 0:
            new_nodes.append(node)
            continue

        remaining_text = node.text
        for link_alt, link_link in links:
            add_section, remaining_text = remaining_text.split(f"[{link_alt}]({link_link})", 1)
            if add_section != "":
                new_nodes.append(TextNode(add_section, TextType.TEXT))
            new_nodes.append(TextNode(link_alt, TextType.LINK, link_link))

        if remaining_text != "":
            new_nodes.append(TextNode(remaining_text, TextType.TEXT))

    return new_nodes


def text_to_textnodes(text: str) -> list[TextNode]:
    textnodes: list[TextNode] = []
    textnodes.append(TextNode(text, TextType.TEXT))

    textnodes = split_nodes_delimiter(textnodes, "**", TextType.BOLD)
    textnodes = split_nodes_delimiter(textnodes, "_", TextType.ITALIC)
    textnodes = split_nodes_delimiter(textnodes, "`", TextType.CODE)

    textnodes = split_nodes_image(textnodes)
    textnodes = split_nodes_link(textnodes)

    return textnodes

