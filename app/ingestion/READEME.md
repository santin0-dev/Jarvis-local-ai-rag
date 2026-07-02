# Ingestion Module

Purpose:
Find files, read their contents, split them into chunks, and attach metadata.

Flow:
1. file_walker.py finds valid files from Jarvis_Knowledge.
2. parsers/ reads text from different file types.
3. chunker.py splits text into smaller pieces.
4. metadata.py creates useful file and chunk metadata.

This module does not create embeddings or answer questions.
It only prepares clean text for indexing.




ingestion prepares text
indexing stores/searches text
generation answers using retrieved text




# Monkey explanation:


file_walker finds files.
parser reads file content.
chunker will split that content later.
metadata will describe the file later.



the flow becomes
file_walker.py -> text_parser.py -> chunker.py -> metadata.py



# Monkey Monkey explanation of entire module

file_walker.py
finds the file

text_parser.py
reads the file

chunker.py
splits the text

metadata.py
describes the file

document_store.py
saves it

embedder.py
turns it into vectors

vector_store.py
stores searchable meaning