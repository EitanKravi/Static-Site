class HTMLNode:
    def __init__(self, tag: str = None,
                 value: str = None,
                 children: list["HTMLNode"] = None,
                 props: dict[str, str] = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError()

    def props_to_html(self) -> str:
        if self.props is None:
            return ""
        elif len(self.props) == 0:
            return ""

        props_html = ""
        for key, value in self.props.items():
            props_html += f' {key}="{value}"'

        return props_html

    def __repr__(self):
        return f"tag: {self.tag}\nvalue: {self.value}\nchildren: {self.children}\nprops: {self.props}"


class LeafNode(HTMLNode):
    def __init__(self, tag: str,
                 value: str,
                 props: dict[str, str] = None):
        super().__init__(tag=tag, value=value, props=props)

    def to_html(self):
        if self.value is None:
            raise ValueError("LeafNode need a value (not None)")

        if self.tag is None:
            return self.value

        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"tag: {self.tag}\nvalue: {self.value}\nprops: {self.props}"


class ParentNode(HTMLNode):
    def __init__(self, tag: str,
                 children: list["HTMLNode"],
                 props: dict[str, str] = None):
        super().__init__(tag=tag, children=children, props=props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("ParentNode need a tag (not None)")
        if self.children is None or len(self.children) == 0:
            raise ValueError("ParentNode need a children (not None)")

        children_html = ""
        for child in self.children:
             children_html += child.to_html()

        return f"<{self.tag}{self.props_to_html()}>{children_html}</{self.tag}>"
