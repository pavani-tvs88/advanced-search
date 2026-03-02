# advanced-search

> Example project demonstrating semantic search over a small book dataset using ChromaDB
> and the `sentence-transformers` library for embedding generation.

This repository contains a lightweight Python script (`similarity_books.py`) that:

1. Creates a ChromaDB collection with **book metadata** and **embedded text documents**
2. Performs **vector similarity searches** and **metadata filtering** to find books matching
   various queries (fantasy, dystopian, highly-rated, etc.)
3. Shows how to combine semantic queries with structured filters for advanced search

## 📦 Requirements

```bash
pip install -r requirements.txt
```

The `requirements.txt` currently includes:

- `chromadb` – vector database client
- `sentence-transformers` – embedding model provider

## 🚀 Usage

The project includes a convenient `Makefile` with the most common commands:

```bash
# install dependencies into your active Python environment
make install

# run the example script
make run

# remove Python cache files
make clean

# lint source code (requires flake8)
make lint
```

Alternatively you can run the script directly:

```bash
python similarity_books.py
```

## 🔎 What the script does

- Defines eight sample books with rich metadata (title, author, genre, year, rating, pages,
  description, themes, setting).  
- Inserts them into a Chroma collection using an `all-MiniLM-L6-v2` embedding model.  
- Executes multiple example searches:
  - Similarity queries ("magical fantasy adventure...")
  - Genre-based and rating-based metadata filters
  - Combined semantic + metadata searches (e.g. dystopian books rated 4.0+)
  - Length-based and era-based filters
- Prints nicely formatted results to the console.

## 🛠️ Customization

You can modify `similarity_books.py` to:

- Add your own documents or metadata fields
- Switch the embedding model by adjusting `ef = ...`
- Use different query strings or filter conditions

To experiment with a real ChromaDB server, set the `CHROMA_API_KEY`/`CHROMA_SERVER_URL`
environment variables and create the client accordingly.

## 📄 License

MIT
