from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    QUOTE = "quote"
    CODE = "code"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def block_to_block_type(block):
    if block.startswith("# ") or block.startswith("## ") or block.startswith("### ") or block.startswith("#### ") or block.startswith("##### ") or block.startswith("###### "):
        return BlockType.HEADING
    
    elif block.startswith("```") and block.endswith("```"):
        if "\n" in block:
            return BlockType.CODE
        return BlockType.PARAGRAPH
    
    elif block.startswith("> ") or block.startswith(">"):
        for line in block.split("\n"):
            if not line.startswith(">"):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE
    
    elif block.startswith("- "):
        for line in block.split("\n"):
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
        return BlockType.UNORDERED_LIST
    
    elif block == "" or block.isspace():
        return BlockType.PARAGRAPH
    
    elif block[0].isdigit() and block[1:3] == ". ":
        number = 1
        for line in block.split("\n"):
            if not line.startswith(f"{number}. "):
                return BlockType.PARAGRAPH
            number += 1
        return BlockType.ORDERED_LIST
        
    else:
        return BlockType.PARAGRAPH


