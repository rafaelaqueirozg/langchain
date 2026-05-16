# Agents and Tools Exercises

This folder contains exercises that demonstrate how to manage memory in LangChain applications. The examples focus on implementing short-term and long-term memory strategies to enhance conversational AI systems.

## About Memory Management

LLMs (Large Language Models) are stateless by design, meaning they do not retain information between interactions. Each interaction requires the full conversation history to be sent, as the model does not inherently store context.

### Types of Memory

Memory in AI systems can be categorized into two types: **short-term memory** and **long-term memory**.

#### Short-Term Memory

Short-term memory is used during a single transaction, conversation, or processing task. It temporarily stores context, either in memory or a transient database, to maintain coherence within the current interaction.

#### Long-Term Memory

Long-term memory involves persisting conversation history in a database. This allows the system to retrieve and use past interactions to provide context for future conversations. Summarization techniques are often employed to condense historical data, reducing token usage while preserving essential information.

### Practical Applications

- **Short-Term Memory**: Useful for maintaining context within a single session, such as answering follow-up questions.
- **Long-Term Memory**: Enables continuity across sessions, such as remembering user preferences or ongoing projects.

By effectively managing memory, AI systems can deliver more coherent and context-aware interactions, enhancing user experience and reducing computational overhead.

## Overview

This folder contains exercises that demonstrate how to manage memory in LangChain applications. The examples focus on implementing short-term and long-term memory strategies to enhance conversational AI systems.

### Contents

- **`1-historical-storage.py`**: Demonstrates how to use in-memory storage for maintaining session history. This example shows how to persist conversation context within a session and retrieve it for coherent interactions.

- **`2-sliding-window-storage.py`**: Implements a sliding window strategy for managing memory. This approach trims conversation history to fit within a token limit, ensuring efficient use of resources while maintaining context. The assistant also responds with short jokes when possible, adding a playful touch to the interaction.

### Key Concepts

- **In-Memory Storage**: Useful for maintaining session-specific context without persisting data.
- **Sliding Window Memory**: A technique to manage token limits by retaining only the most relevant parts of the conversation history.

These exercises provide a foundation for building more advanced memory management systems in LangChain applications.