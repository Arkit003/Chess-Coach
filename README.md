# ♟️ Beyond Best Move — AI Chess Review

Beyond Best Move is an explainable AI-powered chess review application that analyzes PGN games and provides natural-language coaching for every move.

Unlike traditional chess engines that only display evaluation scores, Beyond Best Move combines **Stockfish**, **custom heuristic agents**, and an **LLM** to explain *why* a move was good or bad in a way that is easy to understand.

---

## ✨ Features

- 📄 Upload and review any PGN game
- ♟️ Stockfish-powered position analysis
- 🧠 Explainable AI commentary
- ⚠️ Tactical threat detection using a Null Move heuristic
- 💾 Cached move analysis for faster navigation
- 🔄 Move-by-move review workflow
- ⚡ FastAPI backend with a modular architecture
- 🎨 React frontend

---

# 🏗️ Architecture

```text
                 PGN Upload
                      │
                      ▼
                  Parser
                      │
                      ▼
               ReviewSession
                      │
                      ▼
               ReviewService
                      │
        ┌─────────────┴─────────────┐
        ▼                           ▼
  EngineHandler               Heuristic Agent
    (Stockfish)                 (Null Move)
        │                           │
        └─────────────┬─────────────┘
                      ▼
                  Chess LLM
                      │
                      ▼
               Natural Language
                 Commentary
```

---

# 📂 Project Structure

```text
src/
│
├── api/
│   ├── analyze.py
│   └── review.py
│
├── core/
│   ├── engine_handler.py
│   └── heuristic_agent.py
│
├── game_review/
│   ├── parser.py
│   ├── review_service.py
│   └── session.py
│
├── llm/
│   ├── commentry.py
│   └── prompts.py
│
├── schema/
│
├── dependencies.py
│
└── main.py
```

---

# ⚙️ Backend Workflow

## 1. Upload PGN

**Endpoint**

```http
POST /review/upload
```

The backend:

- Parses the PGN
- Creates a `ReviewSession`
- Stores a persistent `ReviewService`
- Returns game metadata

---

## 2. Analyze a Move

**Endpoint**

```http
GET /review/move/{idx}
```

The backend:

- Checks the cache
- Runs Stockfish (if needed)
- Executes heuristic analysis
- Generates AI commentary
- Caches the result
- Returns the analysis

---

# 🧠 Explainable AI Pipeline

The project intentionally separates chess reasoning from language generation.

## ♟️ Stockfish

Responsible for:

- Position evaluation
- Best move generation
- Principal variation analysis

---

## ⚠️ Heuristic Agent

Currently implemented:

- Null Move heuristic

The heuristic detects immediate tactical threats by allowing the opponent an extra move and observing the evaluation change.

Planned heuristic modules:

- Hanging pieces
- Fork detection
- Pin detection
- Skewer detection
- King safety
- Pawn structure
- Passed pawns
- Opening recognition

---

## 🤖 Chess LLM

The language model **does not evaluate chess positions directly**.

Instead, it receives:

- Engine evaluations
- Best moves
- Heuristic outputs

and converts them into natural-language coaching.

This architecture minimizes hallucinations while keeping chess reasoning grounded in engine analysis.

---

# 🛠️ Tech Stack

## Backend

- Python
- FastAPI
- Pydantic
- python-chess
- Stockfish

## AI

- Stockfish
- Custom Explainable Heuristics
- LLM-powered Commentary

## Frontend

- React
- TypeScript
- Vite
- Tailwind CSS
- react-chessboard
- chess.js

---

# 🚀 Getting Started

## Clone the repository

```bash
git clone https://github.com/<your-username>/Beyond-Best-Move.git
cd Beyond-Best-Move
```

## Install dependencies

```bash
pip install -r requirements.txt
```

## Start the backend

```bash
uvicorn src.main:app --reload
```

The API will be available at:

```
http://localhost:8000
```

Swagger documentation:

```
http://localhost:8000/docs
```

---

# 📡 API Endpoints

## Upload a Game

```http
POST /review/upload
```

Uploads a PGN and initializes a review session.

---

## Review a Move

```http
GET /review/move/{idx}
```

Returns AI commentary for the selected move.

---

## Analyze a Position

```http
POST /analyze
```

Standalone endpoint used for testing engine evaluation and commentary generation on a single position.

---

# 📈 Current Status

- ✅ PGN parsing
- ✅ Review session management
- ✅ FastAPI backend
- ✅ Stockfish integration
- ✅ Null Move heuristic
- ✅ AI commentary generation
- ✅ Move analysis caching
- 🚧 React frontend
- 🚧 Additional heuristic modules

---

# 🗺️ Roadmap

- Interactive game review interface
- Move quality classification (Brilliant, Great, Good, Inaccuracy, Mistake, Blunder)
- Additional heuristic agents
- Opening recognition
- Personalized coaching
- Principal variation visualization
- Game statistics dashboard
- Multi-game support
- Multi-user sessions

---

# 💡 Design Philosophy

Beyond Best Move follows a **System 2 AI** approach.

Rather than allowing a language model to reason about chess positions directly, the application combines deterministic engine analysis with explainable heuristic agents. The LLM acts solely as a natural-language translator, converting structured chess insights into educational commentary.

This approach produces more reliable, transparent, and explainable feedback while minimizing hallucinations.

---

# 📄 License

This project is released under the MIT License.