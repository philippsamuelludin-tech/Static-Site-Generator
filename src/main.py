import os
import shutil
from generate_pages_recusive import generate_pages_recursively
from pathlib import Path

def main():
    copy_static_to_public(os.getcwd())
    generate_pages_recursively("./content", "template.html", "./public")
    


def copy_static_to_public(current_dir: str, src_folder: str = "static", dst_folder: str = "public") -> list[str]:
    """
    Recursively copies all files from `src_folder` into `dst_folder`.

    Args:
        current_dir: Base directory containing both folders.
        src_folder:  Source folder name (default: 'static').
        dst_folder:  Destination folder name (default: 'public').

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