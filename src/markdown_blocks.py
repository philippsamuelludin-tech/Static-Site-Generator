def markdown_to_blocks(markdown):
    list_of_block = markdown.split("\n\n")
    list_of_blocks = []
    for line in list_of_block:
        line = line.strip()
        if line == "":
            pass
        else:
            list_of_blocks.append(line)        
    return list_of_blocks

