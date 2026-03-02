# Importing necessary modules from the chromadb package:
# chromadb is used to interact with the Chroma DB database,
# embedding_functions is used to define the embedding model
import chromadb
from chromadb.utils import embedding_functions

# Define the embedding function using SentenceTransformers
# This function will be used to generate embeddings (vector representations) for the data
ef = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

# Creating an instance of ChromaClient to establish a connection with the Chroma database
client = chromadb.Client()

# Defining a name for the collection where data will be stored or accessed
# This collection is likely used to group related records, such as employee data
collection_name = "employee_collection"

# Defining a function named 'main'
# This function is used to encapsulate the main operations for creating collections,
# generating embeddings, and performing similarity search
def main():
    try:
        # Creating a collection using the ChromaClient instance
        # The 'create_collection' method creates a new collection with the specified configuration
        collection = client.create_collection(
            # Specifying the name of the collection to be created
            name=collection_name,
            # Adding metadata to describe the collection
            metadata={"description": "A collection for storing employee data"},
            # Configuring the collection with cosine distance and embedding function
            configuration={
                "hnsw": {"space": "cosine"},
                "embedding_function": ef
            }
        )
        print(f"Collection created: {collection.name}")

        # List of book dictionaries with comprehensive details for advanced search
        books = [
            {
                "id": "book_1",
                "title": "The Great Gatsby",
                "author": "F. Scott Fitzgerald",
                "genre": "Classic",
                "year": 1925,
                "rating": 4.1,
                "pages": 180,
                "description": "A tragic tale of wealth, love, and the American Dream in the Jazz Age",
                "themes": "wealth, corruption, American Dream, social class",
                "setting": "New York, 1920s"
            },
            {
                "id": "book_2",
                "title": "To Kill a Mockingbird",
                "author": "Harper Lee",
                "genre": "Classic",
                "year": 1960,
                "rating": 4.3,
                "pages": 376,
                "description": "A powerful story of racial injustice and moral growth in the American South",
                "themes": "racism, justice, moral courage, childhood innocence",
                "setting": "Alabama, 1930s"
            },
            {
                "id": "book_3",
                "title": "1984",
                "author": "George Orwell",
                "genre": "Dystopian",
                "year": 1949,
                "rating": 4.4,
                "pages": 328,
                "description": "A chilling vision of totalitarian control and surveillance society",
                "themes": "totalitarianism, surveillance, freedom, truth",
                "setting": "Oceania, dystopian future"
            },
            {
                "id": "book_4",
                "title": "Harry Potter and the Philosopher's Stone",
                "author": "J.K. Rowling",
                "genre": "Fantasy",
                "year": 1997,
                "rating": 4.5,
                "pages": 223,
                "description": "A young wizard discovers his magical heritage and begins his education at Hogwarts",
                "themes": "friendship, courage, good vs evil, coming of age",
                "setting": "England, magical world"
            },
            {
                "id": "book_5",
                "title": "The Lord of the Rings",
                "author": "J.R.R. Tolkien",
                "genre": "Fantasy",
                "year": 1954,
                "rating": 4.5,
                "pages": 1216,
                "description": "An epic fantasy quest to destroy a powerful ring and save Middle-earth",
                "themes": "heroism, friendship, good vs evil, power corruption",
                "setting": "Middle-earth, fantasy realm"
            },
            {
                "id": "book_6",
                "title": "The Hitchhiker's Guide to the Galaxy",
                "author": "Douglas Adams",
                "genre": "Science Fiction",
                "year": 1979,
                "rating": 4.2,
                "pages": 224,
                "description": "A humorous space adventure following Arthur Dent across the galaxy",
                "themes": "absurdity, technology, existence, humor",
                "setting": "Space, various planets"
            },
            {
                "id": "book_7",
                "title": "Dune",
                "author": "Frank Herbert",
                "genre": "Science Fiction",
                "year": 1965,
                "rating": 4.3,
                "pages": 688,
                "description": "A complex tale of politics, religion, and ecology on a desert planet",
                "themes": "power, ecology, religion, politics",
                "setting": "Arrakis, distant future"
            },
            {
                "id": "book_8",
                "title": "The Hunger Games",
                "author": "Suzanne Collins",
                "genre": "Dystopian",
                "year": 2008,
                "rating": 4.2,
                "pages": 374,
                "description": "A teenage girl fights for survival in a brutal televised competition",
                "themes": "survival, oppression, sacrifice, rebellion",
                "setting": "Panem, dystopian future"
            },
        ]


        # Create comprehensive text documents for each book
        book_documents = []
        for book in books:
            document = f"{book['title']} by {book['author']}. {book['description']} "
            document += f"Themes: {book['themes']}. Setting: {book['setting']}. "
            document += f"Genre: {book['genre']} published in {book['year']}."
            book_documents.append(document)

        
        # Adding book data to the collection with comprehensive metadata
        collection.add(
            ids=[book["id"] for book in books],
            documents=book_documents,
            metadatas=[{
                "title": book["title"],
                "author": book["author"],
                "genre": book["genre"],
                "year": book["year"],
                "rating": book["rating"],
                "pages": book["pages"]
            } for book in books]
        )


        # Retrieving all items from the specified collection
        # The 'get' method fetches all records stored in the collection
        all_items = collection.get()
        # Logging the retrieved items to the console for inspection or debugging
        print("Collection contents:")
        print(f"Number of documents: {len(all_items['documents'])}")

        # Perform comprehensive book search demonstrations
        perform_book_search(collection)

    except Exception as error:
        # Catching and handling any errors that occur within the 'try' block
        # Logs the error message to the console for debugging purposes
        print(f"Error: {error}")


def perform_book_search(collection):
    """
    Perform various book search examples demonstrating similarity search and metadata filtering
    """
    print("\n" + "="*60)
    print("BOOK SEARCH EXAMPLES")
    print("="*60)
    
    # Example 1: Similarity search for magical fantasy novels
    print("\n1. SEARCHING FOR MAGICAL FANTASY ADVENTURES:")
    print("-" * 60)
    query_text = "magical fantasy adventure with friendship and courage"
    results = collection.query(
        query_texts=[query_text],
        n_results=3
    )
    print(f"Query: '{query_text}'")
    for i, (doc_id, document, distance) in enumerate(zip(
        results['ids'][0], results['documents'][0], results['distances'][0]
    )):
        metadata = results['metadatas'][0][i]
        print(f"  {i+1}. {metadata['title']} by {metadata['author']}")
        print(f"     Genre: {metadata['genre']} | Published: {metadata['year']} | Rating: {metadata['rating']}★")
        print(f"     Similarity Score: {distance:.4f}")
    
    # Example 2: Find books by specific genres using metadata filtering
    print("\n2. BROWSING BY GENRE - FANTASY & SCIENCE FICTION:")
    print("-" * 60)
    results = collection.get(
        where={"genre": {"$in": ["Fantasy", "Science Fiction"]}}
    )
    print(f"Found {len(results['ids'])} books in these genres:")
    for i, doc_id in enumerate(results['ids']):
        metadata = results['metadatas'][i]
        print(f"  - {metadata['title']} ({metadata['genre']}) - {metadata['rating']}★ - {metadata['pages']} pages")
    
    # Example 3: Search for highly-rated books
    print("\n3. FINDING HIGHLY-RATED BOOKS (Rating 4.3+):")
    print("-" * 60)
    results = collection.get(
        where={"rating": {"$gte": 4.3}}
    )
    print(f"Found {len(results['ids'])} highly-rated books:")
    for i, doc_id in enumerate(results['ids']):
        metadata = results['metadatas'][i]
        print(f"  - {metadata['title']} by {metadata['author']}")
        print(f"    Rating: {metadata['rating']}★ | Year: {metadata['year']}")
    
    # Example 4: Search for books about rebellion and dystopian futures
    print("\n4. SEARCHING FOR DYSTOPIAN REBELLION STORIES:")
    print("-" * 60)
    query_text = "dystopian society rebellion oppression survival"
    results = collection.query(
        query_texts=[query_text],
        n_results=4,
        where={"rating": {"$gte": 4.0}}
    )
    print(f"Query: '{query_text}' (filtered by rating 4.0+)")
    for i, (doc_id, document, distance) in enumerate(zip(
        results['ids'][0], results['documents'][0], results['distances'][0]
    )):
        metadata = results['metadatas'][0][i]
        print(f"  {i+1}. {metadata['title']} ({metadata['year']})")
        print(f"     Author: {metadata['author']} | Rating: {metadata['rating']}★")
        print(f"     Similarity Score: {distance:.4f}")
    
    # Example 5: Search for adventure and exploration themes
    print("\n5. SEARCHING FOR ADVENTURE & EXPLORATION BOOKS:")
    print("-" * 60)
    query_text = "adventure exploration epic quest heroism"
    results = collection.query(
        query_texts=[query_text],
        n_results=3
    )
    print(f"Query: '{query_text}'")
    for i, (doc_id, document, distance) in enumerate(zip(
        results['ids'][0], results['documents'][0], results['distances'][0]
    )):
        metadata = results['metadatas'][0][i]
        print(f"  {i+1}. {metadata['title']}")
        print(f"     {metadata['pages']} pages | Similarity: {distance:.4f}")
    
    # Example 6: Classic literature search
    print("\n6. SEARCHING FOR CLASSIC LITERATURE:")
    print("-" * 60)
    results = collection.get(
        where={"genre": "Classic"}
    )
    print(f"Found {len(results['ids'])} classic books:")
    for i, doc_id in enumerate(results['ids']):
        metadata = results['metadatas'][i]
        print(f"  - {metadata['title']} by {metadata['author']} ({metadata['year']})")
        print(f"    Rating: {metadata['rating']}★ | Pages: {metadata['pages']}")
    
    # Example 7: Combined search - Modern sci-fi with good ratings
    print("\n7. SEARCHING FOR MODERN SCIENCE FICTION (Post-1970, Rating 4.2+):")
    print("-" * 60)
    query_text = "science fiction futuristic technology space"
    results = collection.query(
        query_texts=[query_text],
        n_results=3,
        where={
            "$and": [
                {"year": {"$gte": 1970}},
                {"rating": {"$gte": 4.2}}
            ]
        }
    )
    print(f"Query: '{query_text}' with filters (post-1970, rating 4.2+)")
    for i, (doc_id, document, distance) in enumerate(zip(
        results['ids'][0], results['documents'][0], results['distances'][0]
    )):
        metadata = results['metadatas'][0][i]
        print(f"  {i+1}. {metadata['title']} ({metadata['year']})")
        print(f"     Author: {metadata['author']} | Rating: {metadata['rating']}★")
        print(f"     Similarity Score: {distance:.4f}")
    
    # Example 8: Search by book length
    print("\n8. SEARCHING FOR EPIC-LENGTH BOOKS (700+ pages):")
    print("-" * 60)
    results = collection.get(
        where={"pages": {"$gte": 700}}
    )
    print(f"Found {len(results['ids'])} epic-length books:")
    for i, doc_id in enumerate(results['ids']):
        metadata = results['metadatas'][i]
        print(f"  - {metadata['title']} by {metadata['author']}")
        print(f"    {metadata['pages']} pages | Rating: {metadata['rating']}★")
    
    print("\n" + "="*60)
    print("SEARCH EXAMPLES COMPLETE")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()