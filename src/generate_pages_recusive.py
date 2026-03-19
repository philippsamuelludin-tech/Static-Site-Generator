import os
from pathlib import Path
from generate_page import generate_page

def generate_pages_recursively(dir_path_content, template_path, dest_dir_path, basepath):
    for file in os.listdir(dir_path_content):
        full_path = os.path.join(dir_path_content, file)
        full_path = Path(os.path.join(dir_path_content, file))

        if os.path.isfile(full_path) and full_path.suffix == '.md':

            generate_page(full_path, template_path, os.path.join(dest_dir_path, full_path.stem + ".html"), basepath)

        elif os.path.isdir(full_path):

            new_dest_dir_path = os.path.join(dest_dir_path, full_path.name)
            os.makedirs(new_dest_dir_path, exist_ok=True)
            generate_pages_recursively(full_path, template_path, new_dest_dir_path, basepath)
    


    