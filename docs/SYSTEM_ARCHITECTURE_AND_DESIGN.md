# System Architecture and Design – BharatVoice AI

**Project Name:** BharatVoice AI  
**Document:** System Architecture and Design  
**Phase:** Phase 3  
**Version:** 1.0  
**Status:** Initial Design  
**Previous Phase:** Research and Planning  
**Next Phase:** Environment Setup and Implementation

---

# 1. Introduction

## 1.1 Purpose

This document describes the system architecture and technical design of BharatVoice AI, a multilingual, voice-first Generative AI assistant designed to make artificial intelligence more accessible to people across India.

The document defines the overall system structure, internal components, data flow, communication between modules, database design, API interfaces, and project organization.

It serves as the technical blueprint for implementing BharatVoice AI.

## 1.2 Project Overview

BharatVoice AI allows users to interact with an AI assistant using spoken Hindi, English, and Hinglish.

The application integrates three major AI capabilities:

1. Speech-to-Text (STT): Converts spoken language into text.
2. Large Language Model (LLM): Understands queries and generates contextual responses.
3. Text-to-Speech (TTS): Converts generated text into spoken audio.

The initial implementation will use Sarvam AI services for speech recognition, conversational response generation, and speech synthesis.

## 1.3 Design Objectives

The primary objectives of the system design are:

- Develop a modular and maintainable architecture.
- Separate frontend, backend, AI services, and database components.
- Support voice-based and text-based conversations.
- Enable Hindi, English, and Hinglish interactions.
- Maintain conversation context across multiple messages.
- Protect API credentials and application data.
- Support testing, debugging, and future enhancements.
- Provide a foundation for deployment and scalability.

---

# 2. Technology Stack

The following technologies are selected for the initial implementation.

| Component | Technology | Purpose |
|---|---|---|
| Programming Language | Python | Core application development |
| Frontend | Streamlit | User interface |
| Backend | FastAPI | REST API development |
| Speech-to-Text | Sarvam Saaras v4 | Speech recognition |
| Large Language Model | Sarvam-105B | AI response generation |
| Text-to-Speech | Sarvam Bulbul v4 Flash | Voice generation |
| Database | SQLite | Conversation storage |
| Data Validation | Pydantic | Request and response validation |
| API Communication | REST APIs | Frontend-backend communication |
| Testing | Pytest | Automated testing |
| Version Control | Git and GitHub | Source code management |
| Deployment | Render or equivalent | Application hosting |

Note: Model availability, API parameters, supported languages, and pricing must be verified against the latest Sarvam AI documentation during implementation.

---

# 3. High-Level System Architecture

## 3.1 Architecture Overview

BharatVoice AI follows a modular client-server architecture.

The system is divided into four major layers:

1. Presentation Layer
2. Application Layer
3. AI Processing Layer
4. Data Layer

### 3.1.1 Presentation Layer

The presentation layer provides the interface through which users interact with BharatVoice AI.

Technology: Streamlit

Responsibilities:

- Display the chat interface.
- Capture microphone input.
- Accept text-based queries.
- Display recognized speech transcripts.
- Display AI-generated responses.
- Play generated audio responses.
- Display conversation history.

### 3.1.2 Application Layer

The application layer manages the business logic and coordinates communication between the frontend, AI services, and database.

Technology: FastAPI

Responsibilities:

- Receive frontend requests.
- Validate incoming data.
- Process text and audio queries.
- Manage conversation sessions.
- Retrieve conversation history.
- Communicate with Sarvam AI services.
- Handle errors and exceptions.
- Store conversation records.
- Return responses to the frontend.

### 3.1.3 AI Processing Layer

The AI processing layer provides the intelligence and speech capabilities of the system.

It contains three primary services.

**Speech-to-Text Service – Saaras v4**

- Receives recorded audio.
- Converts speech into text.
- Supports the initial Hindi and English language requirements.
- Processes Hinglish audio where supported by the selected transcription configuration.

**LLM Service – Sarvam-105B**

- Receives recognized text.
- Processes user queries.
- Uses relevant conversation context.
- Generates meaningful responses.
- Supports Hindi and English conversational responses.

**Text-to-Speech Service – Bulbul v4 Flash**

- Receives generated text.
- Converts text into speech.
- Generates audio responses.
- Returns audio to the backend.

### 3.1.4 Data Layer

Technology: SQLite

Responsibilities:

- Store conversation sessions.
- Store user messages.
- Store assistant responses.
- Maintain message timestamps.
- Support conversation history retrieval.

Audio recordings will be processed temporarily in the initial implementation rather than permanently stored.

---

## 3.2 High-Level Architecture Diagram

The following diagram illustrates the overall architecture and communication between the system components.

```mermaid
flowchart TD
    U["User"]

    subgraph PL["Presentation Layer"]
        FE["Streamlit Frontend"]
        MIC["Microphone Input"]
        UI["Chat Interface and Audio Player"]
    end

    subgraph AL["Application Layer"]
        API["FastAPI Backend"]
        CHAT["Chat Controller"]
        SESSION["Conversation Manager"]
    end

    subgraph AI["AI Processing Layer"]
        STT["Sarvam Saaras v4<br/>Speech-to-Text"]
        LLM["Sarvam-105B<br/>Response Generation"]
        TTS["Sarvam Bulbul v4 Flash<br/>Text-to-Speech"]
    end

    subgraph DL["Data Layer"]
        DB[("SQLite Database")]
    end

    U --> MIC
    MIC --> FE
    FE --> API
    API --> CHAT
    CHAT --> STT
    STT --> CHAT
    CHAT --> SESSION
    SESSION <--> DB
    SESSION --> LLM
    LLM --> CHAT
    CHAT --> TTS
    TTS --> CHAT
    CHAT --> API
    API --> UI
    UI --> U
```

### Architecture Explanation

1. The user provides a voice or text query.
2. The Streamlit frontend sends the request to FastAPI.
3. FastAPI determines whether speech recognition is required.
4. If audio is provided, Saaras converts it into text.
5. The conversation manager retrieves relevant previous messages.
6. Sarvam-105B generates an appropriate response.
7. Bulbul converts the generated response into audio when voice output is requested.
8. The backend stores the conversation messages.
9. The final response is returned to Streamlit.
10. The frontend displays the response and plays the audio when available.

---

# 4. Component Architecture

## 4.1 Component Description

The application will contain the following major components.

| Component | Responsibility |
|---|---|
| Frontend Interface | User interaction and response display |
| Audio Recorder | Captures microphone input |
| API Client | Communicates with FastAPI |
| API Controller | Handles incoming backend requests |
| Speech Recognition Service | Converts audio into text |
| Language Handler | Manages language preferences |
| Conversation Manager | Maintains conversational context |
| LLM Service | Generates AI responses |
| Speech Generation Service | Converts text into audio |
| Database Manager | Handles database operations |
| Error Handler | Manages API and application errors |

## 4.2 Component Diagram

```mermaid
flowchart TB
    subgraph FRONTEND["Frontend Components"]
        UI["Chat Interface"]
        REC["Audio Recorder"]
        PLAYER["Audio Player"]
        CLIENT["API Client"]
    end

    subgraph BACKEND["Backend Components"]
        ROUTER["API Router"]
        VALIDATOR["Request Validator"]
        CONTROLLER["Chat Controller"]
        LANG["Language Handler"]
        CONV["Conversation Manager"]
        ERROR["Error Handler"]
    end

    subgraph SERVICES["AI Services"]
        STT["Speech-to-Text Service"]
        LLM["LLM Service"]
        TTS["Text-to-Speech Service"]
    end

    subgraph DATABASE["Database Components"]
        DBMAN["Database Manager"]
        DB[("SQLite")]
    end

    UI --> REC
    REC --> CLIENT
    UI --> CLIENT
    CLIENT --> ROUTER
    ROUTER --> VALIDATOR
    VALIDATOR --> CONTROLLER
    CONTROLLER --> STT
    STT --> LANG
    LANG --> CONV
    CONV <--> DBMAN
    DBMAN <--> DB
    CONV --> LLM
    LLM --> TTS
    TTS --> CONTROLLER
    CONTROLLER --> CLIENT
    CLIENT --> PLAYER
    ERROR -.-> CONTROLLER
```

## 4.3 Component Responsibilities

### Audio Recorder

Captures voice input from the user's microphone and prepares the recorded audio for backend processing.

### API Client

Sends HTTP requests to FastAPI and handles the returned responses.

### API Router

Defines the available backend endpoints and directs requests to the appropriate controllers.

### Request Validator

Validates request parameters, session identifiers, text inputs, and audio metadata.

### Language Handler

Manages language preferences and response-language instructions.

### Conversation Manager

Maintains conversation history and prepares contextual messages for the LLM.

### Speech Recognition Service

Integrates the Saaras v4 API to convert user audio into text.

### LLM Service

Integrates Sarvam-105B to generate contextually relevant responses.

### Speech Generation Service

Integrates Bulbul v4 Flash to generate spoken responses.

### Database Manager

Handles database connections, message storage, session retrieval, and database operations.

---

# 5. Data Flow Diagram (DFD)

Data Flow Diagrams illustrate how data moves through the application.

## 5.1 DFD Level 0 – Context Diagram

Level 0 represents BharatVoice AI as a single system and identifies its interactions with external entities.

### External Entities

1. User
2. Sarvam AI Services

### Data Store

1. Conversation Database

### DFD Level 0 Diagram

```mermaid
flowchart LR
    USER["User"]
    SYSTEM(("BharatVoice AI"))
    SARVAM["Sarvam AI Services"]
    DB[("Conversation Database")]

    USER -->|"Voice Query / Text Query"| SYSTEM
    SYSTEM -->|"Text Response / Audio Response"| USER

    SYSTEM -->|"Audio, Text and Model Requests"| SARVAM
    SARVAM -->|"Transcript, Generated Response and Audio"| SYSTEM

    SYSTEM -->|"Save and Retrieve Conversations"| DB
    DB -->|"Conversation History"| SYSTEM
```

### Explanation

- The user sends a voice or text query.
- BharatVoice AI processes the request.
- Sarvam AI services provide speech recognition, response generation, and speech synthesis.
- The application database stores and retrieves conversation records.
- The system returns the final text and audio response to the user.

---

## 5.2 DFD Level 1 – Detailed Data Flow

Level 1 divides the main system into individual processing activities.

### Processes

- P1: Capture User Input
- P2: Speech Recognition
- P3: Language and Context Management
- P4: AI Response Generation
- P5: Speech Generation
- P6: Response Delivery

### Data Stores

- D1: Conversation Sessions
- D2: Conversation Messages

### DFD Level 1 Diagram

```mermaid
flowchart TD
    USER["User"]

    P1(("P1: Capture User Input"))
    P2(("P2: Speech Recognition"))
    P3(("P3: Language and Context Management"))
    P4(("P4: AI Response Generation"))
    P5(("P5: Speech Generation"))
    P6(("P6: Response Delivery"))

    D1[("D1: Conversation Sessions")]
    D2[("D2: Conversation Messages")]

    SARVAM["Sarvam AI APIs"]

    USER -->|"Voice or Text"| P1

    P1 -->|"Audio Input"| P2
    P1 -->|"Text Input"| P3

    P2 <-->|"Speech Recognition Request / Transcript"| SARVAM
    P2 -->|"Recognized Text"| P3

    P3 <-->|"Session Information"| D1
    P3 <-->|"Previous Messages"| D2

    P3 -->|"User Query and Context"| P4
    P4 <-->|"LLM Request / Generated Text"| SARVAM

    P4 -->|"Generated Response"| P5
    P5 <-->|"Speech Generation Request / Audio"| SARVAM

    P5 -->|"Text and Generated Audio"| P6
    P6 -->|"Final Response"| USER

    P3 -->|"Save User Message"| D2
    P4 -->|"Save Assistant Message"| D2
```

### Explanation of Processes

**P1 – Capture User Input**

Accepts text or audio from the frontend.

**P2 – Speech Recognition**

Processes voice input using Saaras v4 and produces a transcript.

This process is skipped for text-based queries.

**P3 – Language and Context Management**

Identifies the selected response language, retrieves conversation history, and prepares the contextual input.

**P4 – AI Response Generation**

Sends the user query and relevant context to Sarvam-105B and receives the generated answer.

**P5 – Speech Generation**

Converts the generated response into audio using Bulbul v4 Flash when voice output is requested.

**P6 – Response Delivery**

Returns the generated text and optional audio to the frontend.

---

# 6. Sequence Diagrams

Sequence diagrams represent the order of interactions between components.

## 6.1 Voice Conversation Sequence Diagram

```mermaid
sequenceDiagram
    actor User
    participant UI as Streamlit
    participant API as FastAPI
    participant STT as Saaras v4
    participant DB as SQLite
    participant LLM as Sarvam-105B
    participant TTS as Bulbul v4 Flash

    User->>UI: Speak a question
    UI->>API: Upload audio and session ID

    API->>STT: Send audio for transcription
    STT-->>API: Return transcript

    API->>DB: Retrieve conversation history
    DB-->>API: Return previous messages

    API->>LLM: Send transcript and context
    LLM-->>API: Return generated response

    API->>TTS: Send response text
    TTS-->>API: Return generated audio

    API->>DB: Save user and assistant messages

    API-->>UI: Return transcript, text and audio
    UI-->>User: Display text and play audio
```

## 6.2 Text Conversation Sequence Diagram

```mermaid
sequenceDiagram
    actor User
    participant UI as Streamlit
    participant API as FastAPI
    participant DB as SQLite
    participant LLM as Sarvam-105B
    participant TTS as Bulbul v4 Flash

    User->>UI: Enter text query
    UI->>API: Send text and session ID

    API->>DB: Retrieve conversation history
    DB-->>API: Return previous messages

    API->>LLM: Send query and context
    LLM-->>API: Return generated response

    API->>TTS: Generate voice response
    TTS-->>API: Return audio

    API->>DB: Save conversation messages
    API-->>UI: Return response text and audio

    UI-->>User: Display and play response
```

Note: Voice generation can be optional for text-only interactions depending on the selected output mode.

---

# 7. Use Case Diagram

## 7.1 Actors

The primary actor is the User.

The user interacts with BharatVoice AI through the application interface.

## 7.2 Use Cases

The system supports the following use cases:

- Start a conversation.
- Enter a text query.
- Record a voice query.
- View recognized speech.
- Receive an AI-generated response.
- Listen to a voice response.
- View conversation history.
- Start a new conversation.
- Delete a conversation.

## 7.3 Use Case Diagram

```mermaid
flowchart LR
    USER["User"]

    subgraph SYSTEM["BharatVoice AI"]
        UC1(["Start Conversation"])
        UC2(["Enter Text Query"])
        UC3(["Record Voice Query"])
        UC4(["View Transcription"])
        UC5(["Receive AI Response"])
        UC6(["Listen to Audio Response"])
        UC7(["View Conversation History"])
        UC8(["Start New Conversation"])
        UC9(["Delete Conversation"])
    end

    USER --- UC1
    USER --- UC2
    USER --- UC3
    USER --- UC4
    USER --- UC5
    USER --- UC6
    USER --- UC7
    USER --- UC8
    USER --- UC9
```

### Use Case Explanation

| Use Case | Description |
|---|---|
| Start Conversation | Creates a new conversation session |
| Enter Text Query | Allows the user to submit a text question |
| Record Voice Query | Captures spoken input |
| View Transcription | Displays recognized speech |
| Receive AI Response | Displays the generated answer |
| Listen to Audio Response | Plays generated speech |
| View Conversation History | Retrieves previous messages |
| Start New Conversation | Creates a fresh session |
| Delete Conversation | Removes a conversation and its messages |

---

# 8. Activity Diagram

The activity diagram represents the overall workflow of BharatVoice AI.

```mermaid
flowchart TD
    START([Start])
    OPEN["Open BharatVoice AI"]
    SESSION["Create or Select Conversation"]
    INPUT{"Select Input Type"}

    TEXT["Enter Text Query"]
    AUDIO["Record Voice Query"]
    STT["Convert Speech into Text"]
    VALIDATE{"Is Input Valid?"}

    HISTORY["Retrieve Conversation History"]
    LLM["Generate AI Response"]
    SAVE["Save Conversation Messages"]
    MODE{"Voice Output Enabled?"}

    TTS["Generate Speech Audio"]
    DISPLAY["Display Text Response"]
    PLAY["Play Audio Response"]
    END([End])

    START --> OPEN
    OPEN --> SESSION
    SESSION --> INPUT

    INPUT -->|"Text"| TEXT
    INPUT -->|"Voice"| AUDIO

    TEXT --> VALIDATE
    AUDIO --> STT
    STT --> VALIDATE

    VALIDATE -->|"No"| INPUT
    VALIDATE -->|"Yes"| HISTORY

    HISTORY --> LLM
    LLM --> SAVE
    SAVE --> MODE

    MODE -->|"Yes"| TTS
    MODE -->|"No"| DISPLAY

    TTS --> DISPLAY
    DISPLAY --> PLAY
    PLAY --> END

    DISPLAY --> END
```

### Activity Explanation

1. The user opens the application.
2. A conversation session is created or selected.
3. The user chooses text or voice input.
4. If voice is selected, the system performs speech recognition.
5. The input is validated.
6. Previous conversation history is retrieved.
7. The LLM generates an appropriate response.
8. Conversation messages are saved.
9. If voice output is enabled, the system generates audio.
10. The final response is displayed and audio is played when available.

---

# 9. Database Architecture

## 9.1 Database Selection

SQLite is selected for the initial version because:

- It is lightweight.
- It requires minimal configuration.
- It supports relational data storage.
- It is suitable for local development.
- It integrates easily with Python.

The application will use two primary database tables:

1. Sessions
2. Messages

## 9.2 Entity Relationship Diagram (ER Diagram)

```mermaid
erDiagram
    SESSIONS ||--o{ MESSAGES : contains

    SESSIONS {
        TEXT id PK
        DATETIME created_at
        DATETIME updated_at
    }

    MESSAGES {
        INTEGER id PK
        TEXT session_id FK
        TEXT role
        TEXT content
        TEXT input_type
        TEXT language
        DATETIME created_at
        INTEGER latency_ms
    }
```

## 9.3 Table Design

### Table 1: Sessions

Stores information about individual conversations.

| Field | Data Type | Constraint | Description |
|---|---|---|---|
| id | TEXT | Primary Key | Unique session identifier |
| created_at | DATETIME | NOT NULL | Session creation timestamp |
| updated_at | DATETIME | NOT NULL | Last activity timestamp |

### Table 2: Messages

Stores messages exchanged between the user and the AI assistant.

| Field | Data Type | Constraint | Description |
|---|---|---|---|
| id | INTEGER | Primary Key, Auto Increment | Unique message identifier |
| session_id | TEXT | Foreign Key | Associated conversation |
| role | TEXT | NOT NULL | user or assistant |
| content | TEXT | NOT NULL | Message content |
| input_type | TEXT | NOT NULL | text or voice |
| language | TEXT | NULL | Message language |
| created_at | DATETIME | NOT NULL | Message timestamp |
| latency_ms | INTEGER | NULL | Processing duration |

### 9.4 Database Relationships

- One session can contain multiple messages.
- Every message belongs to one session.
- A session identifier uniquely identifies a conversation.
- Messages are retrieved using the session identifier.
- Deleting a session should also delete its associated messages.

### 9.5 Database Operations

The application will perform the following database operations:

- Create a new session.
- Retrieve existing sessions.
- Update session activity timestamps.
- Insert user messages.
- Insert assistant responses.
- Retrieve messages for a session.
- Delete sessions and associated messages.

Audio files will not be permanently stored in the initial database.

---

# 10. Backend API Design

## 10.1 API Overview

The frontend will communicate with the backend using REST APIs.

Backend Framework: FastAPI

Base URL during local development:

`http://localhost:8000`

API Version:

`/api/v1`

## 10.2 API Endpoint Specification

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check backend status |
| POST | `/api/v1/chat/text` | Submit a text query |
| POST | `/api/v1/chat/voice` | Submit an audio query |
| GET | `/api/v1/sessions` | Retrieve conversation sessions |
| GET | `/api/v1/sessions/{session_id}/messages` | Retrieve session messages |
| DELETE | `/api/v1/sessions/{session_id}` | Delete a conversation |

## 10.3 Text Chat API

**Endpoint:**

`POST /api/v1/chat/text`

**Request Body:**

```json
{
  "session_id": "session_001",
  "message": "Mujhe Python programming samjhao",
  "language": "hi",
  "voice_output": true
}
```

**Response:**

```json
{
  "session_id": "session_001",
  "user_message": "Mujhe Python programming samjhao",
  "assistant_response": "Python ek programming language hai...",
  "language": "hi",
  "audio": null,
  "status": "success"
}
```

The audio field will contain generated audio data when voice output is enabled.

## 10.4 Voice Chat API

**Endpoint:**

`POST /api/v1/chat/voice`

**Content Type:**

`multipart/form-data`

**Request Parameters:**

| Parameter | Type | Description |
|---|---|---|
| audio | File | Recorded audio |
| session_id | String | Conversation identifier |
| language | String | Optional language preference |
| voice_output | Boolean | Whether to generate audio response |

**Expected Processing:**

1. Receive the uploaded audio.
2. Validate the audio file.
3. Transcribe audio through Saaras.
4. Retrieve conversation context.
5. Generate a response through Sarvam-105B.
6. Generate audio through Bulbul when requested.
7. Save conversation records.
8. Return transcript, text response, and optional audio.

## 10.5 Session APIs

### Retrieve Sessions

`GET /api/v1/sessions`

Returns the available conversation sessions.

### Retrieve Messages

`GET /api/v1/sessions/{session_id}/messages`

Returns messages associated with a specific conversation.

### Delete Session

`DELETE /api/v1/sessions/{session_id}`

Deletes the specified conversation and its associated messages.

## 10.6 Health Check API

**Endpoint:**

`GET /health`

Example response:

```json
{
  "status": "healthy",
  "application": "BharatVoice AI"
}
```

---

# 11. Project Folder Structure

The project will follow a modular structure to keep different application components separate.

```text
BharatVoice-AI/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   │
│   │   ├── api/
│   │   │   └── routes/
│   │   │       ├── chat.py
│   │   │       ├── sessions.py
│   │   │       └── health.py
│   │   │
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   └── security.py
│   │   │
│   │   ├── services/
│   │   │   ├── speech_to_text.py
│   │   │   ├── llm_service.py
│   │   │   ├── text_to_speech.py
│   │   │   └── conversation.py
│   │   │
│   │   ├── database/
│   │   │   ├── connection.py
│   │   │   ├── models.py
│   │   │   └── repository.py
│   │   │
│   │   └── schemas/
│   │       ├── chat.py
│   │       └── session.py
│   │
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── app.py
│   ├── components/
│   │   ├── chat_interface.py
│   │   ├── audio_recorder.py
│   │   └── audio_player.py
│   │
│   └── services/
│       └── api_client.py
│
├── tests/
│   ├── test_chat.py
│   ├── test_speech_to_text.py
│   ├── test_llm.py
│   ├── test_text_to_speech.py
│   └── test_database.py
│
├── data/
│   └── evaluation/
│       └── test_utterances.csv
│
├── docs/
│   ├── PROBLEM_STATEMENT.md
│   ├── RESEARCH_AND_PLANNING.md
│   └── SYSTEM_ARCHITECTURE_AND_DESIGN.md
│
├── .gitignore
├── README.md
└── requirements.txt
```

## 11.1 Folder Responsibilities

| Folder | Responsibility |
|---|---|
| backend/app/api/ | Backend API endpoints |
| backend/app/core/ | Configuration and security |
| backend/app/services/ | AI integrations and application logic |
| backend/app/database/ | Database operations |
| backend/app/schemas/ | Request and response validation |
| frontend/ | Streamlit application |
| frontend/components/ | Frontend UI components |
| frontend/services/ | Backend API communication |
| tests/ | Automated tests |
| data/evaluation/ | Speech and response evaluation data |
| docs/ | Project documentation |

---

# 12. Error Handling and Security Design

## 12.1 Error Handling

The application must handle failures gracefully.

| Error | Expected Handling |
|---|---|
| Microphone unavailable | Display microphone error |
| Empty audio input | Request a new recording |
| Invalid audio format | Return validation error |
| Speech recognition failure | Display transcription error |
| LLM API failure | Display response generation error |
| TTS failure | Return text response if available |
| Network failure | Display connection error |
| Database failure | Log error and return appropriate response |

The application should not expose internal API credentials or sensitive error details to users.

## 12.2 Security Requirements

- Store API keys in environment variables.
- Use a `.env` file for local development.
- Never commit `.env` to GitHub.
- Keep API communication on the backend.
- Validate uploaded audio files.
- Apply upload size and duration limits.
- Avoid logging sensitive user information.
- Restrict access to stored conversation data where applicable.
- Use HTTPS in production.

## 12.3 Privacy Requirements

- Process user audio temporarily.
- Avoid retaining audio unless explicitly required and consented to.
- Store only necessary conversation data.
- Provide a way to delete conversations.
- Clearly disclose third-party API processing.
- Follow applicable data protection requirements.

---

# 13. Scalability and Future Enhancements

The initial architecture is designed for a working MVP. Future versions may include:

### 13.1 Additional Language Support

Add more Indian languages such as Bengali, Tamil, Telugu, Marathi, and Kannada after validating model coverage.

### 13.2 Real-Time Voice Conversations

Implement streaming speech input and output for more natural conversations.

### 13.3 Advanced Conversation Memory

Introduce long-term user preferences and more advanced context management with explicit privacy controls.

### 13.4 PostgreSQL Integration

Replace SQLite with PostgreSQL if the application grows and requires concurrent access and more advanced database capabilities.

### 13.5 Authentication

Introduce user registration, login, and personalized conversation history.

### 13.6 Alternative AI Providers

Allow alternative speech and LLM providers through modular service interfaces.

---

# 14. Architecture Design Conclusion

The system architecture and design phase establishes the technical blueprint for BharatVoice AI.

The proposed architecture separates the frontend, backend, AI processing services, and database into independent components.

The system uses Streamlit for user interaction, FastAPI for backend orchestration, Sarvam AI services for speech recognition and conversational response generation, and SQLite for conversation storage.

The architecture supports both voice-based and text-based interactions and is designed to accommodate future language expansion and additional AI capabilities.

The diagrams and technical specifications presented in this document will guide the actual implementation of the application.

The next phase will focus on environment setup, dependency installation, API configuration, and implementation of the initial text-based chatbot.

---

# 15. References

1. Sarvam AI Official Website: https://www.sarvam.ai/
2. Sarvam AI Developer Documentation: https://docs.sarvam.ai/
3. FastAPI Documentation: https://fastapi.tiangolo.com/
4. Streamlit Documentation: https://docs.streamlit.io/
5. Python Documentation: https://docs.python.org/3/
6. SQLite Documentation: https://www.sqlite.org/docs.html
7. Mermaid Documentation: https://mermaid.js.org/

---

# 16. Document Information

| Field | Value |
|---|---|
| Project Name | BharatVoice AI |
| Document Name | System Architecture and Design |
| Document File | SYSTEM_ARCHITECTURE_AND_DESIGN.md |
| Phase | Phase 3 |
| Version | 1.0 |
| Architecture Type | Modular Client-Server Architecture |
| Frontend | Streamlit |
| Backend | FastAPI |
| AI Provider | Sarvam AI |
| Database | SQLite |
| Status | Initial Design Completed |
| Next Phase | Phase 4 – Environment Setup and Implementation |

**BharatVoice AI – Making AI Conversations More Accessible Through Indian Languages.**