# LangChain Study Repository

## Introduction

This repository is designed to study and explore **LangChain**, a powerful framework for building applications with large language models (LLMs). It contains practical exercises, examples, and implementations covering various LangChain features and use cases.

## Environment Configuration

### 1. Virtual Environment Setup

Create and activate a Python virtual environment:

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### 2. Install Dependencies

Install required packages using pip:

```bash
pip install -r requirements.txt
```

### 3. Environment Variables

- Copy the `.env.example` file in the project root and rename it to `.env`.
- Open the `.env` file and replace the values for your actual API keys obtained as instructed below.


## Main Topics

Each folder contains exercises and examples related to specific LangChain concepts:

### [1 - Core Fundamentals](1-fundamentals/README.md)

- **Introduction to LangChain**: Fundamental concepts and first integration with LLMs
- **Integration with OpenAI**: Setting up and using OpenAI models with LangChain
- **Integration with Google Gemini**: Setting up and using Google Gemini models with LangChain
- **Prompt Templates**: Creating reusable prompt templates for dynamic input
- **Chat Prompts**: Building conversational prompts for multi-turn interactions

### [2 - Chains and Processing](2-chains-and-processing/README.md)

- **Starting with Chains**: Introduction to LangChain chains and their basic usage
- **Chains with Decorators**: Using decorators to create custom chain functionality
- **Runnable Lambda**: Implementing lambda functions within chain pipelines
- **Processing Pipeline**: Building multi-step processing workflows with chains
- **Text Splitters**: Splitting long texts in chunks for processing
- **Summarization**: Implementing text summarization using LangChain chains
- **Summarization with Map-Reduce**: Advanced summarization using map-reduce pattern for large documents
- **Summarization Pipeline**: Complete pipeline for document summarization and processing

### [3 - Agents and Tools](3-agents-and-tools/README.md)

- **Agents and Tools**: Examples demonstrating how to build reactive agents and integrate external tools with LangChain. The exercises show how to wire tools into agents, compose prompts for agent reasoning, and reuse prompt components from a prompt hub.
- **Custom Tools**: Creating custom tools with the `@tool` decorator.
- **ReAct Agents**: Implementing agents that reason and act.
- **Agent Executors**: Orchestrating agents with multiple tools.
- **Prompt Hub**: Using pre-defined prompts from the LangChain community.

### [4 - Memory Management](4-memory-management/README.md)

- **Chat History**: Implementing persistent conversation history.
- **Message Memory**: Storing and retrieving messages within sessions.
- **Memory Trimming**: Using sliding window techniques to manage limited context.
- **Session Management**: Managing multiple conversation sessions.

### [5 - Loaders and Vector Database](5-loaders-and-vector-database/README.md)

- **WebBaseLoader**: Loading data from web pages using LangChain's WebBaseLoader.
- **PDF Loader**: Extracting and processing text from PDF documents.
- **PGVector Ingestion**: Ingesting data into a PostgreSQL database with PGVector for vector storage.
- **Vector Search**: Performing similarity searches on vectorized data stored in PGVector.



## Requirements

### API Keys

To run the codes in this repository, you'll need API keys from both OpenAI and Google Gemini.

#### OpenAI API Key

1. Visit [OpenAI Platform](https://platform.openai.com/)
2. Sign up or log in to your account
3. Navigate to **API keys** section in your account settings
4. Click **Create new secret key**
5. Copy the key and add it to your `.env` file as `OPENAI_API_KEY`

#### Google Gemini API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click **Create API Key**
4. Copy the generated key and add it to your `.env` file as `GEMINI_API_KEY`

### Running the Codes

1. Ensure virtual environment is activated
2. Verify all dependencies are installed: `pip install -r requirements.txt`
3. Confirm `.env` file contains valid API keys
4. Run any script with: `python filename.py`
