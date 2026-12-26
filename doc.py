"""Prints the first code block after a line of a document. Usage: doc.py <file> <text of the line>"""
import os
import re
import sys

text = open(sys.argv[1], encoding="utf-8").read()
start = text.index("\n" + sys.argv[2]) + 1
block = re.search(r"^```\w+\n(.*?)^```", text[start:], re.S | re.M)[1]
# only a candidate changes the address of downloaded files
block = block.replace("https://raw.githubusercontent.com/GG-QandV/mnemostroma/main", os.environ["RAW"])
sys.stdout.reconfigure(encoding="utf-8", newline="\n")
print(block)
