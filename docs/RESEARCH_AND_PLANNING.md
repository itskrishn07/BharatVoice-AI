# Research and Planning – BharatVoice AI

## 1. Introduction

This document describes the research and planning phase of BharatVoice AI. It covers the technical research, technology selection, feasibility analysis, functional and non-functional requirements, system planning, resource requirements, potential risks, and development roadmap.

The purpose of this phase is to establish a clear technical direction before starting implementation.

BharatVoice AI is planned as a multilingual, voice-first Generative AI assistant that enables users across India to interact with artificial intelligence using Hindi, English, and Hinglish.

---

## 2. Research Objectives

The primary objectives of the research phase are:

- To understand existing speech recognition and conversational AI technologies.
- To identify suitable AI models for Indian-language voice processing.
- To evaluate available Speech-to-Text (STT) and Text-to-Speech (TTS) services.
- To select an appropriate Large Language Model (LLM).
- To identify suitable frontend and backend technologies.
- To evaluate the technical feasibility of the proposed system.
- To identify functional and non-functional requirements.
- To analyze potential technical challenges and risks.
- To prepare a development roadmap for implementation.

---

## 3. Research on Existing Technologies

Several technologies and platforms were studied to identify suitable solutions for developing a multilingual voice assistant.

### 3.1 Sarvam AI

Sarvam AI is an Indian artificial intelligence company focused on developing AI models and technologies for Indian languages.

It provides APIs and models for speech recognition, speech generation, translation, and conversational AI.

Sarvam AI has been selected as the primary AI technology provider for BharatVoice AI because of its focus on Indian-language processing.

Official Website: https://www.sarvam.ai/

Developer Documentation: https://docs.sarvam.ai/

#### Relevant Sarvam AI Models

**A. Saaras v4 – Speech-to-Text**

Saaras v4 is a speech recognition model used to convert spoken audio into text.

Its role in BharatVoice AI includes:

- Processing user voice recordings.
- Converting Hindi speech into text.
- Converting English speech into text.
- Supporting code-mixed language transcription.
- Providing recognized text to the conversational AI pipeline.

**B. Sarvam-105B – Large Language Model**

Sarvam-105B is a large language model intended for conversational and language understanding tasks.

Its role in BharatVoice AI includes:

- Understanding user queries.
- Generating contextual responses.
- Responding to questions in Hindi and English.
- Handling conversational interactions.
- Using previous conversation context when generating responses.

**C. Bulbul v4 Flash – Text-to-Speech**

Bulbul v4 Flash is a text-to-speech model that converts written text into spoken audio.

Its role in BharatVoice AI includes:

- Converting generated AI responses into speech.
- Generating Hindi and English audio responses.
- Providing voice output to users.
- Supporting a voice-first conversational experience.

Note: Model availability, API capabilities, supported languages, and pricing will be verified against the latest official documentation before implementation.

---

### 3.2 Other Existing Technologies

The following technologies were also considered during research.

| Technology | Purpose | Research Outcome |
|---|---|---|
| Sarvam AI | Indian-language speech and AI models | Selected as the primary AI provider |
| Google Gemini | General-purpose conversational AI | Considered as an alternative LLM provider |
| Bhashini | Indian-language technology ecosystem | Identified as a potential future integration |
| OpenAI Whisper | Automatic speech recognition | Considered as an alternative STT solution |

The initial implementation will prioritize Sarvam AI to maintain a consistent Indian-language-focused pipeline.

---

## 4. Technology Selection

The following technology stack has been selected for the initial development of BharatVoice AI.

| Component | Selected Technology | Purpose |
|---|---|---|
| Programming Language | Python | Core application development |
| Frontend | Streamlit | User interface |
| Backend | FastAPI | Backend API development |
| Speech-to-Text | Sarvam Saaras v4 | Speech recognition |
| Large Language Model | Sarvam-105B | Response generation |
| Text-to-Speech | Sarvam Bulbul v4 Flash | Speech generation |
| Database | SQLite | Initial data storage |
| API Communication | REST APIs | Frontend-backend communication |
| Testing | Pytest | Application testing |
| Version Control | Git and GitHub | Source code management |
| Deployment | Render or equivalent hosting | Application deployment |

### 4.1 Reason for Technology Selection

**Python**

Python provides a strong ecosystem for artificial intelligence, machine learning, API integration, and audio processing.

**Streamlit**

Streamlit allows rapid development of interactive web applications using Python. It will help us focus on AI functionality instead of spending excessive time on frontend development.

**FastAPI**

FastAPI provides a modern framework for building backend APIs. It supports asynchronous request handling, validation, and automatic API documentation.

**Sarvam AI**

Sarvam AI provides speech and language models focused on Indian languages, making it suitable for the project's primary requirements.

**SQLite**

SQLite is lightweight and suitable for the initial version. It can store conversation metadata and application records without requiring a separate database server.

---

## 5. Technical Feasibility Study

The technical feasibility study evaluates whether the proposed system can be developed using currently available technologies and resources.

| Requirement | Feasibility | Proposed Approach |
|---|---|---|
| Hindi speech recognition | High | Sarvam Saaras v4 |
| English speech recognition | High | Sarvam Saaras v4 |
| Hinglish speech recognition | To be validated | Code-mixed audio testing |
| AI response generation | High | Sarvam-105B |
| Hindi voice generation | High | Bulbul v4 Flash |
| English voice generation | High | Bulbul v4 Flash |
| Conversation history | High | Application-managed session memory |
| Voice-based interaction | High | Browser microphone and audio playback |
| Real-time conversation | Medium | Future optimization |

### Feasibility Conclusion

The initial version of BharatVoice AI is technically feasible because the required speech recognition, language generation, and speech synthesis capabilities are available through existing AI APIs.

The project does not initially require training a new foundational AI model.

The main engineering work will involve integrating these services, managing the conversational pipeline, maintaining context, handling errors, and evaluating system performance.

---

## 6. Functional Requirements

Functional requirements define the operations and capabilities that the system must provide.

| ID | Requirement | Description |
|---|---|---|
| FR-01 | Voice Input | The system must allow users to record audio through a microphone. |
| FR-02 | Speech Recognition | The system must convert recorded speech into text. |
| FR-03 | Language Support | The system must support Hindi and English. |
| FR-04 | Hinglish Support | The system should handle Hindi-English code-mixed conversations. |
| FR-05 | AI Response Generation | The system must generate relevant responses using an LLM. |
| FR-06 | Speech Generation | The system must convert generated responses into audio. |
| FR-07 | Text Display | The system must display recognized queries and generated responses. |
| FR-08 | Conversation History | The system must maintain conversation context across interactions. |
| FR-09 | New Conversation | Users must be able to start a new conversation. |
| FR-10 | Error Handling | The system must handle microphone, network, and API errors. |

---

## 7. Non-Functional Requirements

Non-functional requirements describe the quality, performance, security, and usability expectations of the system.

### 7.1 Performance

- The system should minimize end-to-end response time.
- Audio processing should be efficient.
- API requests should be handled without unnecessary delays.

### 7.2 Reliability

- The system should handle API failures gracefully.
- Failed requests should produce meaningful error messages.
- Temporary network issues should not crash the application.

### 7.3 Usability

- The interface should be simple and user-friendly.
- Users should be able to interact through voice and text.
- The application should be responsive across desktop and mobile browsers.

### 7.4 Security

- API keys must be stored in environment variables.
- Sensitive credentials must never be exposed in frontend code.
- User data should be handled securely.

### 7.5 Privacy

- Audio recordings should not be stored unnecessarily.
- Users should be informed about how their audio and conversation data are processed.
- Data retention should be minimized.

### 7.6 Scalability

- The backend should use modular components.
- Additional Indian languages should be configurable.
- AI providers should be replaceable without redesigning the entire application.

---

## 8. Proposed System Architecture

The initial system will follow a modular client-server architecture.

### 8.1 Architecture Components

**1. Frontend Layer – Streamlit**

Responsibilities:

- Provide the user interface.
- Capture microphone input.
- Display recognized text.
- Display generated AI responses.
- Play generated audio.
- Display conversation history.

**2. Backend Layer – FastAPI**

Responsibilities:

- Receive frontend requests.
- Validate incoming data.
- Communicate with AI services.
- Manage conversation sessions.
- Handle application errors.
- Return processed results to the frontend.

**3. AI Processing Layer**

This layer contains the three primary AI components:

- Saaras v4: Speech-to-Text.
- Sarvam-105B: Language understanding and response generation.
- Bulbul v4 Flash: Text-to-Speech.

**4. Database Layer – SQLite**

Responsibilities:

- Store conversation metadata when required.
- Maintain application records.
- Support future conversation history persistence.

### 8.2 Proposed AI Processing Workflow

1. User records a voice query.
2. Frontend sends the audio to the backend.
3. Backend forwards the audio to the Saaras v4 API.
4. Saaras converts the speech into text.
5. Backend sends the recognized text and relevant conversation context to Sarvam-105B.
6. The LLM generates a contextual response.
7. Backend sends the generated response to Bulbul v4 Flash.
8. Bulbul generates speech audio.
9. Backend returns the response text and audio to the frontend.
10. Frontend displays the text and plays the generated audio.

---

## 9. Data Research and Evaluation Strategy

The initial version will use pretrained AI models through APIs instead of training speech recognition or language generation models from scratch.

However, an evaluation dataset will be developed to measure the performance of the integrated system.

### 9.1 Proposed Evaluation Dataset

An initial dataset of approximately 100 test utterances will be prepared.

| Category | Example |
|---|---|
| Hindi | आज मौसम कैसा है? |
| English | Explain artificial intelligence. |
| Hinglish | Mujhe Python programming seekhni hai. |
| Mixed Language | AI aur machine learning mein kya difference hai? |
| Long Queries | Explain how computers learn from data in simple Hindi. |
| Noisy Audio | Voice samples recorded with moderate background noise. |

### 9.2 Dataset Information

Each evaluation record may contain:

- Test case ID.
- Audio file reference.
- Expected transcript.
- Input language category.
- Actual recognized transcript.
- Generated AI response.
- Response latency.
- Evaluation status.

### 9.3 Evaluation Metrics

The following metrics will be considered:

**Word Error Rate (WER)**

Used to evaluate speech recognition accuracy by comparing the predicted transcript with the reference transcript.

**Response Relevance**

Measures whether the generated answer correctly addresses the user's question.

**End-to-End Latency**

Measures the time taken from audio submission to receiving the final response.

**Language Consistency**

Evaluates whether the assistant responds in the expected language.

**Speech Quality**

Evaluates whether the generated audio is understandable and natural.

The initial evaluation dataset will be manually prepared and tested. Performance targets will be finalized after baseline experiments.

---

## 10. API Cost and Resource Planning

BharatVoice AI will initially depend on external AI APIs for speech recognition, response generation, and speech synthesis.

Therefore, API usage and infrastructure costs must be considered during development.

The following are illustrative speech API cost calculations based on the published pricing reviewed during initial planning. Prices should be rechecked before implementation.

| Service | Reference Price |
|---|---|
| Saaras Speech-to-Text | ₹0.49 per minute |
| Bulbul v4 Flash | ₹2 per 1,000 characters |

### Example Calculation

Assume one interaction contains:

- 1 minute of input audio.
- 500 characters of generated speech.

Estimated STT and TTS cost:

Speech-to-Text = ₹0.49

Text-to-Speech = (500 / 1000) × ₹2 = ₹1.00

Total estimated speech API cost = ₹1.49

This calculation excludes LLM usage, taxes, retries, and hosting costs.

Actual expenditure will depend on API pricing, usage volume, and model configuration.

---

## 11. Risk Analysis

Potential risks have been identified along with possible mitigation strategies.

| Risk | Impact | Mitigation Strategy |
|---|---|---|
| Incorrect speech recognition | Incorrect user query interpretation | Test different accents and speech samples |
| Hinglish transcription errors | Reduced conversational accuracy | Evaluate code-mixed speech and transcription settings |
| High API latency | Poor user experience | Optimize requests and measure individual processing stages |
| API failures | Interrupted conversations | Add exception handling and controlled retries |
| High API costs | Increased operating expenses | Track usage and limit audio duration |
| Incorrect language response | Poor conversational experience | Use language-aware prompts and validation |
| Context loss | Inconsistent responses | Maintain conversation history |
| Privacy concerns | Potential misuse of user data | Minimize data retention and protect credentials |

---

## 12. Development Roadmap

The project will be developed incrementally through the following milestones.

### Milestone 1: Basic AI Chatbot

Tasks:

- Configure the Python environment.
- Set up Sarvam API authentication.
- Integrate Sarvam-105B.
- Accept text-based user queries.
- Generate Hindi and English responses.
- Implement basic conversation history.

Expected Deliverable: A working text-based AI chatbot.

### Milestone 2: Speech Recognition

Tasks:

- Integrate Saaras v4.
- Implement microphone audio recording.
- Send audio to the backend.
- Convert speech into text.
- Test Hindi, English, and Hinglish samples.

Expected Deliverable: A working speech-to-text pipeline.

### Milestone 3: Speech Generation

Tasks:

- Integrate Bulbul v4 Flash.
- Convert generated responses into audio.
- Implement audio playback.
- Test voice output in supported languages.

Expected Deliverable: A working text-to-speech pipeline.

### Milestone 4: Full Application Development

Tasks:

- Develop the Streamlit interface.
- Connect the frontend with FastAPI.
- Integrate the complete AI processing pipeline.
- Implement conversation management.
- Add loading indicators and error messages.

Expected Deliverable: A functional multilingual voice assistant.

### Milestone 5: Testing and Evaluation

Tasks:

- Prepare the evaluation dataset.
- Test speech recognition quality.
- Evaluate generated responses.
- Measure end-to-end latency.
- Test API failure handling.
- Optimize system performance.

Expected Deliverable: An evaluated and improved application.

### Milestone 6: Deployment and Documentation

Tasks:

- Prepare production environment variables.
- Deploy the backend.
- Deploy the frontend.
- Test the public application.
- Prepare GitHub documentation.
- Record a project demonstration.

Expected Deliverable: A publicly accessible BharatVoice AI application and complete project documentation.

---

## 13. Initial Development Timeline

The initial development schedule is estimated as follows:

| Week | Focus Area | Expected Deliverable |
|---|---|---|
| Week 1 | API research and text chatbot | Working AI chatbot |
| Week 2 | Speech-to-Text integration | Voice input functionality |
| Week 3 | Text-to-Speech and frontend | Complete voice pipeline |
| Week 4 | Testing, evaluation and deployment | Public application demo |

Estimated development effort: Approximately 56 hours, assuming 2 hours of work per day for four weeks.

The timeline is an initial estimate and may change depending on API access, integration complexity, and testing results.

---

## 14. Required Development Resources

The following resources will be required:

### Software Requirements

- Python 3.
- Visual Studio Code or another Python IDE.
- Git.
- GitHub account.
- FastAPI.
- Streamlit.
- Sarvam AI API credentials.
- SQLite.
- Web browser.

### Hardware Requirements

- Laptop or desktop computer.
- Minimum 8 GB RAM recommended for comfortable development.
- Microphone or headset.
- Stable internet connection.
- Speakers or headphones for audio playback.

Since AI processing will initially be performed through cloud APIs, a dedicated GPU is not required for the initial version.

---

## 15. Research and Planning Conclusion

The research and planning phase establishes the technical foundation for BharatVoice AI.

Based on the research, the project is considered technically feasible using existing speech recognition, large language model, and text-to-speech services.

Sarvam AI has been selected as the primary AI technology provider because its ecosystem aligns with the project's focus on Indian-language communication.

Python, Streamlit, FastAPI, and SQLite have been selected as the initial application development technologies.

The project will follow an incremental development approach, beginning with a text-based chatbot and gradually integrating speech recognition, response generation, and speech synthesis.

The next phase will focus on designing the detailed system architecture, component interactions, data flow, database structure, API interfaces, and project folder organization.

---

## 16. References and Research Resources

The following official documentation and resources will be used throughout the development process.

1. Sarvam AI Official Website: https://www.sarvam.ai/
2. Sarvam AI Developer Documentation: https://docs.sarvam.ai/
3. FastAPI Documentation: https://fastapi.tiangolo.com/
4. Streamlit Documentation: https://docs.streamlit.io/
5. Python Documentation: https://docs.python.org/3/
6. Pytest Documentation: https://docs.pytest.org/
7. SQLite Documentation: https://www.sqlite.org/docs.html/