import os
import shutil
from generate_pages_recusive import generate_pages_recursively
from pathlib import Path
import sys

def main():
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = "/"
    copy_static_to_docs(os.getcwd())
    generate_pages_recursively("./content", "template.html", "./docs", basepath)
    


def copy_static_to_docs(current_dir: str, src_folder: str = "static", dst_folder: str = "docs") -> list[str]:
    """
    Recursively copies all files from `src_folder` into `dst_folder`.

    Args:
        current_dir: Base directory containing both folders.
        src_folder:  Source folder name (default: 'static').
        dst_folder:  Destination folder name (default: 'docs').

    Returns:
        A list of destination paths for all copied files.

    Raises:
        FileNotFoundError: If the source directory does not exist.
    """
    src_dir = os.path.join(current_dir, src_folder)
    dst_dir = os.path.join(current_dir, dst_folder)

    if not os.path.isdir(src_dir):
        raise FileNotFoundError(f"Source directory not found: {src_dir}")

    os.makedirs(dst_dir, exist_ok=True)

    copied = []
    for root, _, files in os.walk(src_dir):
        # Mirror the subdirectory structure in the destination
        relative_root = os.path.relpath(root, src_dir)
        target_root = os.path.join(dst_dir, relative_root)
        os.makedirs(target_root, exist_ok=True)

        for file in files:
            src_path = os.path.join(root, file)
            dst_path = os.path.join(target_root, file)
            shutil.copy2(src_path, dst_path)  # copy2 preserves metadata
            copied.append(dst_path)

    return copied

main()