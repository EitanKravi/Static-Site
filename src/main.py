import textnode


def main():
    text_type = textnode.TextType.LINK
    text_node= textnode.TextNode("This is some anchor text", text_type, "https://www.boot.dev")
    print(text_node)


if __name__ == "__main__":
    main()

