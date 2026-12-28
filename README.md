# DocChat

**Chat with your PDFs, fully local and free.** Upload documents and ask questions. You get answers with clickable citations that open the PDF at the source passage, highlighted. When the answer isn't in your documents, DocChat is designed to say so instead of guessing. See [Results](#results) for how well this works in practice.

![DocChat screenshot](docs/screenshot.png)

Built from scratch, with no LangChain or LlamaIndex, so every stage of the RAG pipeline is visible and explainable.

## Features

- **Citations you can verify.** Every factual sentence ends with `[n]`. Click it to open the PDF at the cited passage, highlighted. A passage can span more than one page.
- **Honest "not found".** Two guards reduce hallucinated answers: a similarity threshold before the LLM is called, and a `NOT_FOUND` sentinel the model can return.
- **Citation checking.** Each cited sentence is compared with its source chunk. Weakly supported claims are flagged as *low confidence*.
- **Hybrid search.** Dense vectors (bge-small) plus BM25 keyword search, merged with Reciprocal Rank Fusion. An optional cross-encoder reranker can be switched on.
- **Semantic cache.** A question that means the same as an earlier one ("How long is the warranty period?" after "How long is the warranty?") gets the earlier answer instantly, without calling the LLM. A strict 0.93 similarity threshold, per-document-selection scoping and a "numbers must match" rule keep "revenue in 2023" from returning the 2024 answer. The cache is cleared whenever a PDF is added or removed.
- **Follow-up questions.** "What about the second one?" is rewritten into a standalone question using the chat history.
- **Streaming answers** over Server-Sent Events, with a Stop button.
- **Document filter.** You can limit questions to selected PDFs.
- **100% local and free.** Ollama runs the LLM, ONNX Runtime runs the embeddings, and ChromaDB and SQLite store everything on disk. No API keys and no PyTorch.
- **Evals.** hit@k and MRR compare dense, hybrid and hybrid+rerank retrieval. An LLM judge scores correctness and faithfulness.

## How it works

```
INGEST   PDF ─► text per page (PyMuPDF) ─► ~500-token chunks with overlap, page numbers kept
             ─► embeddings (bge-small, ONNX) ─► ChromaDB  +  BM25 keyword index

ASK      question ─► (follow-up? rewrite with chat history)
                  ─► semantic cache: same meaning asked before? ─► return cached answer
                  ─► dense top-20  +  BM25 top-20 ─► Reciprocal Rank Fusion ─► [rerank] ─► top 5
                  ─► best match too weak? ─► "I couldn't find that in your documents."
                  ─► LLM answers using numbered sources [1]..[5], streamed token by token
                  ─► citations parsed, validated and support-scored ─► shown in the UI
```

Only the top 5 chunks reach the LLM, so answering costs about the same with 1 PDF or 100. The heavy work (embedding) happens once, at upload.

## Tech stack

| Layer | Tools |
|---|---|
| LLM | [Ollama](https://ollama.com) (`qwen2.5:3b`, `llama3.1:8b`, …) |
| Embeddings / reranker | `BAAI/bge-small-en-v1.5`, `BAAI/bge-reranker-base` on ONNX Runtime |
| Retrieval | ChromaDB (HNSW), rank-bm25, Reciprocal Rank Fusion |
| Backend | Python, FastAPI, SSE streaming, SQLModel + SQLite, PyMuPDF, tiktoken |
| Frontend | React 19, TypeScript, Vite, Tailwind CSS v4, TanStack Query, react-pdf, react-markdown |
| Quality | pytest, custom eval harness with an LLM judge |

## Setup

### Requirements

- **Python 3.11+**
- **Node.js 20+**
- **Ollama** from https://ollama.com/download
- About 4 GB of free disk space (LLM ~2 GB, embedding model ~130 MB). 8 GB of RAM or more is recommended.

### 1. Get the code and a model

```bash
git clone https://github.com/Ammadkk/docchat.git
cd docchat
ollama pull qwen2.5:3b      # good on CPU-only laptops; use llama3.1:8b if you have a GPU
```

### 2. Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate           # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env           # macOS/Linux: cp .env.example .env
```

Open `backend/.env` and set the model you pulled:

```
DOCCHAT_LLM_MODEL=qwen2.5:3b
```

Then start the API:

```bash
python -m uvicorn main:app --reload      # http://localhost:8000/docs
```

### 3. Frontend (second terminal)

```bash
cd frontend
npm install
npm run dev                              # http://localhost:5173
```

Open **http://localhost:5173**, drop in a PDF, wait for the green tick, and ask a question.

> The first upload and the first question are slower because the models are downloaded and loaded into memory.

### Production-style (one process)

```bash
cd frontend && npm run build
cd ../backend && python -m uvicorn main:app
```

FastAPI serves the built frontend at http://localhost:8000.

## Configuration

All settings are optional environment variables in `backend/.env` (see [`.env.example`](backend/.env.example)):

| Variable | Default | Purpose |
|---|---|---|
| `DOCCHAT_LLM_MODEL` | `llama3.1:8b` | Ollama model used for answers |
| `DOCCHAT_OLLAMA_HOST` | `http://localhost:11434` | Ollama server address |
| `DOCCHAT_USE_RERANKER` | `false` | Cross-encoder reranking (downloads ~1.1 GB on first use) |
| `DOCCHAT_TOP_K` | `5` | Chunks sent to the LLM |
| `DOCCHAT_CHUNK_TOKENS` | `500` | Chunk size in tokens |
| `DOCCHAT_MIN_SIMILARITY` | `0.45` | Below this, the app answers "not found" without calling the LLM |
| `DOCCHAT_SEMANTIC_CACHE_ENABLED` | `true` | Reuse answers for questions with the same meaning |
| `DOCCHAT_SEMANTIC_CACHE_THRESHOLD` | `0.93` | How similar two questions must be to share an answer (lower = more hits, more risk) |
| `DOCCHAT_MODEL_BACKEND` | `onnx` | `onnx` (no PyTorch) or `torch` (needs `pip install sentence-transformers`) |

## Testing and evals

```bash
cd backend
pytest                                   # unit tests (no LLM needed)

python cli.py ingest path/to/file.pdf    # try the pipeline from the terminal
python cli.py ask "What is the main conclusion?"

# Evals: evals/dataset.json holds the 30 questions used in Results (upload the same PDFs first).
# For your own documents, start from evals/dataset.example.json and pass --dataset path/to/file.json
python -m evals.run_evals                # overwrites evals/results.md
python -m evals.run_evals --retrieval-only
```

## Results

Baseline from December 2026, using `qwen2.5:3b` on a CPU-only laptop and the default settings.

**Test set:** 30 questions about the public climate plans of three cities, Tallinn (62 pages), Porto (204 pages) and Tampere (174 pages). 24 questions have an answer in the plans and 6 do not. The questions, expected answers and page numbers are in [`dataset.json`](backend/evals/dataset.json).

### Retrieval (24 answerable questions)

| Method | Expected page in top 5 | MRR |
|---|---|---|
| Dense only | 23 / 24 | 0.81 |
| **Hybrid (default)** | **23 / 24** | **0.86** |
| Hybrid + reranker | 22 / 24 | 0.81 |

The reranker was much slower and did not improve the results here, so it stays off by default. The gaps are only one or two questions, too small to show that one method is better in general.

### Answers

| Measure | Score |
|---|---|
| Says "not found" when the answer is not in the documents | 6 / 6 |
| Cites an expected page | 20 / 24 |
| Correct, according to the LLM judge | 22 / 24 |
| Faithful to the sources, according to the LLM judge | 21 / 24 |
| **Fully correct, after manual review** | **16 / 24** |
| Partly correct, after manual review | 5 / 24 |
| Wrong, after manual review | 3 / 24 |

**The LLM judge was too generous.** It is the same small model that writes the answers, and it accepted some that contained mistakes. The manual review is the more reliable score. Every answer and its mark is in [`review.md`](backend/evals/review.md).

What went wrong:

- **False "not found" (2).** The model missed Tallinn's 40% emissions target and its transport target, although both were in the passages it was given.
- **Wrong number (1).** It said Tampere owns 7,000 hectares of forest instead of 7,500.
- **Added errors (2).** It gave the right number of new electric buses in Porto, then invented a fleet total. It also added 228 and 538 and got 763.
- **Incomplete or mixed answers (2).** Tallinn's public transport plans and climate risks.
- **Wrong citation (1).** A correct date was linked to a passage that does not contain it.

In all three wrong answers, retrieval had found the right page. The main weakness is the small language model, not the search.

## Limitations

- **Check important answers against the source.** DocChat can misread numbers, do faulty arithmetic or miss an answer that is there. The citations exist to make checking easy.
- **The support score is not proof.** It measures how similar a sentence is to its source, so a wrong number can still score well.
- **English only.** The embedding model is trained for English, which excludes people whose documents are in other languages.
- **Small test set.** 30 questions on three documents, with one run per question. The questions were written from the plans themselves, so real users will probably phrase theirs less neatly.
- **No user testing yet.** The evaluation measures answers, not whether the tool helps people understand a climate plan.
- **Slow without a GPU.** Answering and grading took about 1.5 to 2 minutes per question on the test laptop.

## Troubleshooting

| Problem | Fix |
|---|---|
| `ollama` is not recognized right after installing | Your terminal still has the old PATH. Fully quit VS Code (File → Exit) or open a new terminal window. |
| Banner says *Model '…' not pulled* | Run `ollama pull <model>` and make sure `DOCCHAT_LLM_MODEL` in `backend/.env` matches. Restart the backend after editing `.env`. |
| `npm` fails in PowerShell with a security error | Use `npm.cmd run dev`, or run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. |
| Backend change doesn't take effect | Another copy of uvicorn may still be holding port 8000. Stop it with Ctrl+C in its terminal. |
| *An Application Control policy has blocked this file* (Windows) | Smart App Control blocks some unsigned DLLs. DocChat avoids PyTorch for this reason. For SQLAlchemy, install its pure-Python wheel (instructions in [`requirements.txt`](backend/requirements.txt)). |
| Answers are slow | On CPU-only machines, use a smaller model (`qwen2.5:3b`, `llama3.2:3b`). |

## Project structure

```
backend/
  main.py              FastAPI app, /api/health, serves the built frontend
  routers/             documents (upload, delete, serve file), chat (SSE), conversations
  ingest.py            PDF → chunks → embeddings → Chroma (runs in the background)
  docchat/             RAG core, no web framework:
    chunker.py, embeddings.py, onnx_models.py, vector_store.py, bm25_index.py,
    retriever.py, semantic_cache.py, llm.py, prompts.py, citations.py, rag.py
  tests/, evals/
frontend/src/
  api/client.ts        typed API client and SSE parser
  hooks/               useDocuments (status polling), useChat (streaming)
  components/          Sidebar, ChatWindow, MessageBubble, CitationChip, SourcesAccordion, PdfPanel, …
```

## Roadmap

- [x] Eval results on public PDFs (30 questions, see [Results](#results))
- [ ] Compare larger LLMs on the same questions
- [ ] Tune the chunk size and prompts
- [ ] Settings panel (model, top-k, reranker)
- [x] OCR for scanned PDFs (RapidOCR, free and offline)
- [ ] Docker Compose (backend + Ollama + frontend)

## License

[MIT](LICENSE)
