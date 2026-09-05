from markdown_to_html import markdown_to_html_node
from title_extracter import extract_titles
import os
from pathlib import Path


def create_file(contact: str, dest_path: str) -> None:
    # create and write the contact into the file
    dir_path = os.path.dirname(dest_path)

    if not os.path.exists(dir_path):
        os.makedirs(dir_path)

    with open(dest_path, "w") as f:
        f.write(contact)


def generate_page(from_path: str, template_path: str, dest_path: str, basepath: str = "/") -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    # start reading from_path file and template_path file
    with open(from_path, "r") as markdown_file:
        markdown = markdown_file.read()

    with open(template_path, "r") as template_file:
        template = template_file.read()

        html_code = markdown_to_html_node(markdown).to_html()

        title_text = markdown.split("\n", 1)[0]
        title = extract_titles(title_text)

        # adding the title and the html code to template and from template to dest_path

        added_title_template = title.join(template.split("{{ Title }}", 1))

        full_html_code = html_code.join(added_title_template.split("{{ Content }}", 1))

        html_code_href_added = full_html_code.replace('href="/', f'href="{basepath}')
        html_code_src_added = html_code_href_added.replace('src="/', f'src="{basepath}')

        create_file(html_code_src_added, dest_path)


def generate_pages_recursive(dir_path_content: str, template_path: str, dest_dir_path: str, basepath: str = "/") -> None:
    files_dirs_list = os.listdir(path=dir_path_content)

    for file_dir in files_dirs_list:
        file_dir_path = os.path.join(dir_path_content, file_dir)
        dest_file_path = os.path.join(dest_dir_path, file_dir)
        dest_file_path_html = Path(dest_file_path).with_suffix(".html")

        if os.path.isfile(file_dir_path):
            generate_page(file_dir_path, template_path, dest_file_path_html, basepath)
        else:
            generate_pages_recursive(file_dir_path, template_path, dest_file_path, basepath)

