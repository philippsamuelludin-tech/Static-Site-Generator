def extract_title(markdown):
    """
    Extract the title from the markdown content. The title is defined as the first line that starts with a single '#' followed by a space.

    Args:
        markdown (str): The markdown content to extract the title from.

    Returns:
        str: The extracted title, or None if no title is found.
    """
    for line in markdown.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return None