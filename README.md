# Week 02 – Practical Assignment
## Multi-model AI Chat Backend

### 1. Project Overview

The Multi-model AI Chat Backend is a Python-based command-line application that demonstrates how to interact with multiple AI providers through a common application interface.

The application supports OpenAI and Google Gemini provider selection. It handles user messages, validates provider names, manages conversations, handles errors and demonstrates asynchronous response streaming.

### 2. Objectives

- Build an interactive command-line chatbot.
- Support multiple AI provider selection.
- Implement OpenAI configuration and authentication.
- Handle missing API credentials with clear local errors.
- Validate Gemini provider selection.
- Handle valid, empty and exception responses.
- Maintain independent conversation histories.
- Demonstrate asynchronous streaming and interrupted streams.

### 3. Technologies Used

- Python 3.14
- OpenAI API
- Google Gemini API
- Python Asyncio
- Python Unittest
- Python-dotenv

### 4. Project Structure

```text
Multi_Model_AI_Chat_Backend/
│
├── main.py
├── chat.py
├── config.py
├── providers.py
├── streaming.py
│
├── test_chat.py
├── test_config.py
├── test_providers.py
├── test_conversation.py
├── test_streaming.py
│
├── evaluation.csv
├── architecture.md
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

### 5. Features

**Interactive Chat Interface**

Allows users to enter messages, receive responses and exit the chatbot.

**Multiple Provider Selection**

Supports OpenAI and Gemini provider selection and rejects unknown provider names.

**Configuration and Authentication**

Checks whether the OpenAI API key is available before creating an OpenAI client. Missing credentials produce a clear configuration error.

**Response Handling**

Handles valid responses, empty responses and simulated API exceptions.

**Conversation Management**

Maintains separate conversation objects with independent message histories.

**Asynchronous Streaming**

Uses an asynchronous generator to produce three text chunks and combines them into one complete response. It also demonstrates interrupted stream handling.

### 6. Installation

Install the required dependencies:

```bash
pip install python-dotenv openai google-genai
```

### 7. Environment Configuration

Create a `.env` file in the project folder.

Add your API credentials:

```env
OPENAI_API_KEY=your_openai_api_key
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder values with your own API keys when using real API integrations.

Never upload your actual API keys to GitHub.

### 8. Running the Application

Run the following command:

```bash
python main.py
```

The application displays a command-line interface where users can interact with the chatbot.

### 9. Running Automated Tests

Execute all automated tests using:

```bash
python -m unittest discover -v
```

The project contains 16 automated test cases across five test files.

### 10. Testing Results

| Test Module | Tests | Result |
|---|---:|---|
| test_chat.py | 3 | PASS |
| test_config.py | 3 | PASS |
| test_providers.py | 4 | PASS |
| test_conversation.py | 3 | PASS |
| test_streaming.py | 3 | PASS |
| **Total** | **16** | **PASS** |

All 16 automated tests were executed successfully.

### 11. Conclusion

The Multi-model AI Chat Backend demonstrates the basic architecture and implementation of a multi-provider AI chat application using Python. It covers provider selection, configuration validation, response handling, independent conversation management and asynchronous streaming.

The project provides practical experience in building modular applications, handling exceptions and testing application components using Python's unittest framework.