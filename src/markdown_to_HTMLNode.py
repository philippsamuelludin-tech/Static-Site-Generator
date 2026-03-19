from htmlnode import HTMLNode, ParentNode, LeafNode
from markdown_blocks import markdown_to_blocks
from block_types import block_to_block_type, BlockType
from inline_markdown import text_to_children
from textnode import TextNode, TextType, text_node_to_html_node
from inline_markdown import split_nodes_delimiter, split_nodes_images, split_nodes_links




def markdown_to_html_node(markdown):
    list_of_blocks = markdown_to_blocks(markdown)
    children = []

    for block in list_of_blocks:
        block_type = block_to_block_type(block)

        if block_type == BlockType.HEADING:
            node = heading_to_html_node(block)
        elif block_type == BlockType.CODE:
            node = code_to_html_node(block)
        elif block_type == BlockType.QUOTE:
            node = quote_to_html_node(block)
        elif block_type == BlockType.UNORDERED_LIST:
            node = unordered_list_to_html_node(block)
        elif block_type == BlockType.ORDERED_LIST:
            node = ordered_list_to_html_node(block)
        else:
            node = paragraph_to_html_node(block)

        children.append(node)

    return ParentNode("div", children)





# Fix 2: lstrip instead of strip to preserve trailing newline
def code_to_html_node(block):
    from textnode import TextNode, TextType, text_node_to_html_node
    text = block[3:-3].lstrip("\n")  # was .strip()
    text_node = TextNode(text, TextType.CODE)
    code_node = text_node_to_html_node(text_node)
    return ParentNode("pre", [code_node])


def text_to_children(text):
    from inline_markdown import text_to_textnodes
    from textnode import text_node_to_html_node
    text_nodes = text_to_textnodes(text)
    return [text_node_to_html_node(t) for t in text_nodes]


def heading_to_html_node(block):
    level = 0
    for char in block:
        if char == "#":
            level += 1
        else:
            break
    text = block[level:].strip()
    return ParentNode(f"h{level}", text_to_children(text))



def quote_to_html_node(block):
    # Strip leading "> " from each line and rejoin
    lines = block.split("\n")
    stripped = "\n".join(line.lstrip(">").strip() for line in lines)
    return ParentNode("blockquote", text_to_children(stripped))


def unordered_list_to_html_node(block):
    items = block.split("\n")
    li_nodes = []
    for item in items:
        text = item[2:].strip()  # strip the "- " or "* " prefix
        li_nodes.append(ParentNode("li", text_to_children(text)))
    return ParentNode("ul", li_nodes)


def ordered_list_to_html_node(block):
    items = block.split("\n")
    li_nodes = []
    for item in items:
        # Strip "1. ", "2. ", etc.
        text = item.split(". ", 1)[1].strip()
        li_nodes.append(ParentNode("li", text_to_children(text)))
    return ParentNode("ol", li_nodes)


def paragraph_to_html_node(block):
    # Collapse newlines within a paragraph into spaces
    text = " ".join(block.split("\n"))
    return ParentNode("p", text_to_children(text))
'''
A few things worth noting:

**`heading_to_html_node`** — counts the `#` characters directly rather than using a regex, which keeps it simple and avoids an import. The level cap at 6 is implicitly enforced by valid markdown, but you could add `min(level, 6)` defensively.

**`code_to_html_node`** — wraps in both `<pre>` and `<code>` since `<pre>` preserves whitespace and `<code>` carries the semantic meaning. Most markdown renderers (and the CommonMark spec) expect both.

**`paragraph_to_html_node`** — joins multi-line paragraphs with a space. Without this, a soft wrap like:
```
Hello
world
'''