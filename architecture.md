# Multi-model AI Chat Backend – Architecture

## 1. Architecture Overview

The Multi-model AI Chat Backend follows a client-server-provider architecture.

The user interacts with a command-line client. The Python application server processes the messages, selects the requested AI provider and handles responses.

The application supports OpenAI and Google Gemini as external AI providers.

## 2. Architecture Diagram

```mermaid
flowchart TD
    A[User] --> B[Client - Command Line Interface]
    B --> C[Python Application Server]

    C --> D[Provider Selector]
    D --> E[OpenAI Provider]
    D --> F[Gemini Provider]

    E --> G[OpenAI API]
    F --> H[Google Gemini API]

    G --> C
    H --> C

    C --> I[Response Handler]
    I --> B

    J[Environment Variables - .env] --> C
    J -. API Key .-> E
    J -. API Key .-> F
```

## 3. Architecture Components

### A. Client

The client is the command-line interface through which users interact with the chatbot.

Responsibilities:
- Accept user messages.
- Allow provider selection.
- Display chatbot responses.
- Allow users to exit the application.

### B. Application Server

The application server is developed using Python.

Responsibilities:
- Process incoming messages.
- Select the appropriate AI provider.
- Validate configuration and credentials.
- Handle empty responses and exceptions.
- Manage conversation history.
- Handle asynchronous streaming.

### C. Provider Boundary

The provider boundary separates the application logic from external AI services.

Supported providers:

1. OpenAI
2. Google Gemini

The provider selector validates the provider name and rejects unsupported providers.

### D. API Key Management

API keys are stored in the server-side `.env` file as environment variables.

- `OPENAI_API_KEY` – OpenAI authentication.
- `GEMINI_API_KEY` – Gemini authentication.

**Important:** API keys must never be exposed in the client interface or uploaded to a public GitHub repository.

## 4. Request and Response Flow

1. The user enters a message through the command-line interface.
2. The Python application receives the message.
3. The provider selector identifies the requested provider.
4. The application checks the required configuration.
5. The selected provider communicates with its external API when an API request is implemented and credentials are available.
6. The application processes the response.
7. The response is returned to the client and displayed to the user.

## 5. Authentication Flow

1. Load environment variables using Python-dotenv.
2. Retrieve the required API key.
3. Check whether the API key is available.
4. If the key is missing, raise a clear local configuration error.
5. If the key is available, create the corresponding provider client.

## 6. Security Considerations

- Store API keys in environment variables.
- Never hardcode API keys in source code.
- Add `.env` to `.gitignore`.
- Validate provider names.
- Handle authentication and API errors safely.
- Keep credentials on the application server rather than the client.

## 7. Conclusion

The architecture separates the command-line client, Python application logic and external AI providers. This modular structure makes it easier to support multiple AI providers, manage authentication, handle responses and maintain conversations.