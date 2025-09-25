Project Description
This project demonstrates a basic Retrieval-Augmented Generation (RAG) system using Ollama for generating text embeddings and ChromaDB for vector storage and retrieval. This application creates a simple knowledge base and then retrieves the most relevant information to answer a query.

The script performs the following steps:

Embedding Generation: It connects to a local Ollama server running the nomic-embed-text model to convert a set of predefined documents ("humans are mortal", "this pen costs 5", "mans are dangerous") into numerical vector representations (embeddings).

Vector Store Creation: It initializes a persistent ChromaDB client and a collection to store these document embeddings.

Data Ingestion: The generated embeddings and their corresponding documents are added to the ChromaDB collection.

Query and Retrieval: A new query ("living beings have knowledge") is embedded using the same Ollama model. This query embedding is then used to find the most semantically similar documents in the ChromaDB collection.

Output: The application prints the IDs of the top two most relevant documents found, demonstrating the retrieval component of a RAG system.

This project is a great starting point for understanding how to combine a local LLM embedding model with a vector database to build a powerful and efficient retrieval system.
