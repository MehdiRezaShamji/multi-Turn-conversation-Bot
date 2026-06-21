# Multi-Turn Conversation Bot

A Python command-line chatbot that uses the Groq API to maintain conversation history, allowing multi-turn interactions with an LLM.

## Features

* Multi-turn conversations
* Conversation history tracking
* Groq API integration
* Environment variable support
* Terminal-based chat interface

## Installation

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

## Run

```bash
python main.py
```

Type your message and chat with the AI.

To exit:

```text
quit
```

## Tech Stack

* Python
* Requests
* python-dotenv
* Groq API

## Example

```text
You: My name is Mehdi
AI: Nice to meet you, Mehdi!

You: What's my name?
AI: Your name is Mehdi.
```
