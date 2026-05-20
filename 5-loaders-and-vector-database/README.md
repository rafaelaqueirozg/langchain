# Document Loaders & RAG Exercises

This folder contains exercises that demonstrate **how to load documents from multiple sources and apply Retrieval-Augmented Generation (RAG) to provide relevant context for AI systems**.

## About Document Loaders & RAG

This topic covers one of the most important building blocks in modern AI applications: **connecting external data sources to language models so they can answer questions based on real, up-to-date, domain-specific information**.

In real-world systems, AI often needs to access information that was never part of the model’s training data — such as company documents, financial reports, spreadsheets, PDFs, websites, or internal files. To solve this, applications use **document loaders**, which standardize how data is ingested from multiple formats, and **RAG**, which retrieves only the most relevant pieces of information and injects them into the model prompt.

This makes it possible to build AI systems that answer using your own data **without requiring fine-tuning**, while still keeping responses grounded in actual documents.

## Overview

This folder includes practical examples designed to:

* **Document Loading**: Read documents from different sources such as websites, PDFs, CSV files, spreadsheets, and Word documents.
* **Embeddings & Vector Storage**: Transform text into embeddings (numerical vectors) and store them in a vector database together with original content and metadata.
* **Semantic Search with RAG**: Convert the user’s query into a vector, find the most semantically similar documents, and use them as context for AI responses.

---

## Core Workflow

The main process explained in this lesson is:

1. **Collect documents from multiple sources**

   * Websites
   * PDFs
   * CSV files
   * Spreadsheets
   * Word documents
   * Other structured or unstructured sources

2. **Process these documents**
   Each document is transformed into:

   * Original text
   * Embedding vector
   * Metadata

3. **Store in a vector database**
   The database typically stores:

   * original text content
   * vector representation (embedding)
   * metadata for filtering and traceability

4. **When a user asks a question**
   Example: *“What is my annual revenue?”*

   The system:

   * converts the question into an embedding
   * compares it against stored document embeddings
   * retrieves the most semantically similar documents
   * selects the top **K** most relevant results
   * injects those results into the prompt sent to the AI model

---

## Why Metadata Matters

An important point highlighted in the lesson is that storing only vectors is not enough.

Metadata can include:

* document type (PDF, CSV, website, etc.)
* source file
* page number
* category (e.g., finance, legal, support)
* extraction origin
* chunk size
* tags for filtering

This allows the system to narrow searches before semantic retrieval.

For example, if the user asks about revenue, the application can first filter documents tagged as **financial**, avoiding irrelevant content such as marketing pages or website descriptions.

---

## Semantic Search Process

The lesson emphasizes that semantic search works by comparing meanings, not exact keywords.

### Example

User asks:

> What is my annual revenue?

Instead of searching the raw text directly, the system:

1. Converts the question into an embedding vector.
2. Compares that vector against document vectors.
3. Calculates similarity using vector distance algorithms.
4. Returns the closest matching chunks.
5. Sends those chunks as context to the language model.

This enables the AI to answer based on related concepts even if the exact phrase does not exist in the documents.

---

## Chunking

A key step in RAG pipelines is **chunking**, which means splitting large documents into smaller pieces before generating embeddings.

This is necessary because embedding an entire large document (such as a 1,000-page PDF) as a single vector would make retrieval inefficient, expensive, and difficult to use within the model’s context window.

Instead, the document is divided into smaller chunks (for example, 800–1500 tokens), and each chunk becomes an independent record in the vector database.

### Why it matters

Chunking improves retrieval because semantic search works on **small relevant sections**, not on the whole document.

This allows the system to:

* retrieve only the most relevant parts of a document
* reduce prompt size
* improve response accuracy
* lower cost and latency

### Overlap

A common issue is losing context when a sentence is split between chunks.

To reduce this, chunking often uses **overlap**, where part of the previous chunk is repeated in the next one.

Example:

* Chunk size: 1000 tokens
* Overlap: 100 tokens

This helps preserve context between chunks and reduces the chance of retrieving incomplete information.

### Important note

There is no fixed ideal chunk size.

Common values:

* **800–1500 tokens**
* **100–250 overlap**

The best configuration depends on the document type and must be tested, since larger chunks improve context but increase cost and latency.

---

## Mermaid Diagram

```mermaid
flowchart LR
    A[Documents: PDF, CSV, Website, DOC] --> B[Document Loader]
    B --> C[Generate Embeddings]
    C --> D[Vector Database]

    D --> E[Original Text]
    D --> F[Embeddings]
    D --> G[Metadata]

    H[User Question] --> I[Convert Question to Embedding]
    I --> J[Semantic Search]

    D --> J
    J --> K[Top K Closest Documents]

    K --> L[Prompt with Context]
    H --> L
    L --> M[AI Response]
```

---

## Example Prompt Pattern

```text
Answer the user's question using the following information:

Information:
{retrieved_documents}

User question:
{question}
```

---

## Key Lesson Takeaways

The class reinforces that **RAG is much more than simply searching documents**.

The real engineering challenges involve:

* extracting clean text from many file formats
* preprocessing and cleaning data
* splitting content into useful chunks
* defining effective metadata
* choosing the right value for **K** (number of retrieved documents)
* constructing good prompts
* evaluating retrieval quality
* testing whether retrieved context actually improves answers

In practice, retrieving documents is relatively easy.
Retrieving the **right** documents consistently is what makes RAG difficult.

---

## Important Insight

Although the general concept of RAG seems straightforward, production-quality implementations require careful decisions around:

* data ingestion strategy
* chunking logic
* embedding model choice
* vector database design
* retrieval ranking
* prompt engineering
* evaluation datasets

That’s why many people say “RAG is simple,” but real systems become complex when accuracy and reliability matter.

The lesson’s main goal is to introduce this pipeline conceptually before moving into practical implementations.
