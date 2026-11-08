# Multi-Agent RAG Debate

Four LLM agents debate a question using your own documents as context. A researcher states the facts, an optimist argues for, a pessimist argues against, and a moderator writes a final report with recommendations.

Built with AutoGen, ChromaDB and GPT-OSS 20B (served by Groq), with a Streamlit chat interface.

<!-- Screenshot: add docs/screenshot.png, then uncomment the next line. -->
<!-- ![App screenshot](docs/screenshot.png) -->

## How it works

```mermaid
flowchart LR
    U[Question + uploaded PDF/TXT] --> R[Retriever<br/>ChromaDB + MiniLM]
    R --> P[Initial prompt:<br/>topic + retrieved context]
    P --> A1[Researcher] --> A2[Optimist] --> A3[Pessimist] --> A4[Moderator]
    A4 --> F[Final report]
```

1. **Indexing.** Uploaded files are split into chunks of 1,000 characters (200 overlap) with LangChain's `RecursiveCharacterTextSplitter`, embedded with `all-MiniLM-L6-v2` (Sentence-Transformers) and stored in ChromaDB.
2. **Retrieval.** The question is embedded and the 3 closest chunks are kept if their cosine distance is below 0.8. They are added to the prompt that starts the debate.
3. **Debate.** An AutoGen `GroupChat` with a fixed speaker order runs one pass: Researcher, then Optimist, then Pessimist, then Moderator. Each agent sees the previous messages.
4. **Report.** The Moderator's message is the conclusion: executive summary, strengths, concerns, recommendations and next steps.

| Agent | Role (from its system prompt) |
|---|---|
| Researcher | Extracts key facts, figures and gaps from the context |
| Optimist | Highlights strengths and opportunities, backed by the research |
| Pessimist | Points out risks and weaknesses, with suggested fixes |
| Moderator | Combines the three views into prioritized recommendations |

## Tech stack

- **AutoGen** (`autogen-agentchat` 0.2): agents and group chat
- **GPT-OSS 20B** (`openai/gpt-oss-20b`, reasoning effort `low`) via the **Groq** OpenAI-compatible API. The project first used `llama-3.1-8b-instant`, which Groq shut down on 2026-08-16.
- **ChromaDB**: vector store
- **Sentence-Transformers**: `all-MiniLM-L6-v2` embeddings
- **LangChain**: text splitting only
- **PyPDF2**: PDF text extraction
- **Streamlit**: chat UI

## Installation

Requires **Python 3.11** (the version tested; installation fails on 3.14) and a free [Groq API key](https://console.groq.com/).

```bash
git clone https://github.com/redax255/multi-agent-rag.git
cd multi-agent-rag
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # then put your key in .env
```

The first run downloads the embedding model (about 90 MB) from Hugging Face.

## Usage

```bash
streamlit run streamlit_app.py
```

1. Upload one or more PDF or TXT files in the sidebar.
2. Type a question, for example: *"Based on this report, should we launch the project this year?"*
3. Wait for the debate to finish. The four agents' messages are then shown in order, ending with the Moderator's report.

The interface labels are in French.

Command-line demos (they call the Groq API):

```bash
python scripts/run_debate.py            # no documents
python scripts/run_debate_with_rag.py   # with a small fictional sample document
```

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

The 19 tests run offline: no API key, no network, no model download. They cover document loading, chunking and search in ChromaDB (with a fake embedding model), retrieval filtering, a full debate with stubbed LLM replies to check the speaker order and the final report, and the HTTP request sent to Groq (model and parameters).

## Project structure

```
agents/        Researcher, Optimist, Pessimist, Moderator (system prompts + AutoGen setup)
core/          DebateOrchestrator: group chat and speaker order
rag/           Document loading, ChromaDB vector store, retriever
scripts/       Manual demo scripts (need a Groq key)
tests/         Offline pytest suite
config.py      Model, RAG and debate settings
streamlit_app.py
```

## Limitations

- **One pass only.** Each agent speaks once (4 LLM calls). Agents do not reply to each other in several rounds.
- **No streaming.** The interface shows the messages only after the whole debate has finished.
- **No evaluation.** The quality of the reports has not been measured.
- **Reasoning model.** GPT-OSS reasoning tokens count toward the 3,072-token output limit. With a long reasoning, an answer can be cut short; the effort is set to `low` to reduce this risk.
- **External model.** The app depends on a model hosted by Groq, which can be retired (as happened with `llama-3.1-8b-instant`). The model name is set in `config.py`.
- **Live run with GPT-OSS not yet verified.** After the switch to `openai/gpt-oss-20b`, the request format is checked by the tests, but no debate has been run against the Groq API yet.
- **Response cache.** AutoGen 0.2 caches LLM replies in `.cache/` (default seed 41). The same question on the same documents replays the previous debate; delete `.cache/` to get a new one.
- **Limited retrieval.** At most 3 chunks (truncated to 500 characters each) reach the agents, and only once, in the first prompt.
- **Re-indexing on every question.** A new ChromaDB collection is built for each question, and old collections stay on disk in `data/chroma_db/`.
- **Single user, local use.** Uploads replace the previous files in `data/documents/`. Messages are rendered as raw HTML in the chat, so the app is not meant to be exposed publicly.
- **Old pinned versions.** The dependencies date from 2024 and do not install on recent Python versions.
- **Prompt in the chat.** The prompt that starts the debate (with the retrieved context) is shown in the chat as a Researcher message.

## Author

Reda Ikarnade · [GitHub](https://github.com/redax255) · [LinkedIn](https://www.linkedin.com/in/reda-ikarnade)

## License

[MIT](LICENSE)
