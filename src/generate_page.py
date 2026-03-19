import os
from markdown_to_HTMLNode import markdown_to_html_node
from htmlnode import HTMLNode, ParentNode, LeafNode
from extract_title import extract_title



def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path, "r") as f:
        markdown_file = f.read()
    with open(template_path, "r") as g:
        template_file = g.read()
    html_node = markdown_to_html_node(markdown_file)
    html_content = html_node.to_html()
    title = extract_title(markdown_file)
    template_file = template_file.replace("{{ Title }}", title)
    template_file = template_file.replace("{{ Content }}", html_content)
    template_file = template_file.replace('href="/', 'href="' + basepath)
    template_file = template_file.replace('src="/', 'src="' + basepath)

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    with open(dest_path, "w") as h:
        h.write(template_file)
        

