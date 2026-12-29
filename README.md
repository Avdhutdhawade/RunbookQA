# RunbookQA

An AI-assisted prototype for answering engineering questions from a small set of local Markdown notes. The sample incidents are fictional. Search works offline after Python dependencies are installed. Generating prose requires a local Ollama service and a downloaded chat model.

## Browser demo

[Search the sample runbooks](https://avdhutdhawade.github.io/RunbookQA/) or open `docs/index.html` from a local copy. The static demo uses the same word overlap baseline as the Python app. It searches a fixed snapshot of 12 fictional passages in your browser. Queries stay in the browser. FastAPI, SQLite BM25 and Ollama are available in the local version.

## Run on Windows

Clone or unzip the project and open PowerShell in the folder containing app.py. Use Python 3.11 or 3.12 with SQLite FTS5 enabled. The following commands avoid changing the PowerShell execution policy.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe evaluate.py
.\.venv\Scripts\python.exe -m uvicorn app:app --host 127.0.0.1 --port 8381
```

Open [the web app](http://127.0.0.1:8381/) or [the API explorer](http://127.0.0.1:8381/docs). Select **Kafka delays** to see ranked passages. Switch between BM25 and word overlap and search again. Press Ctrl+C to stop the web server.

On Linux or macOS, use python3 to create the environment and .venv/bin/python for the remaining commands.

## Optional LLM demo

With Ollama running locally and sufficient disk space for the model, run this command in a separate terminal.

```powershell
ollama pull qwen2.5:1.5b
```

Check the local model option and ask "Why does Postman work but OPTIONS returns 405 in the browser?" Compare the generated answer with the cited passages. To use another local model, set the OLLAMA_MODEL environment variable before launching the Python server. The application sends the question and selected excerpts to the local Ollama service on port 11434 only when generation is selected.

If Ollama is unavailable, search results remain usable. If the model returns malformed JSON, no sources or an unknown passage number, the server hides its answer. A valid source number does not prove that the passage supports the claim. Check the evidence manually.

## What the evaluation measures

The 20 synthetic queries in cases.json each have one expected section among 12 example passages. The evaluation runs both rankers over the same notes and displays every top-one miss. Hit@1 counts the questions whose first result matches the label. Hit@3 accepts a match in the first three. MRR@3 averages reciprocal ranks, assigning zero when the target is absent.

| Method | Hit@1 | Hit@3 | MRR@3 |
| --- | --- | --- | --- |
| Unique word overlap | 19/20 | 19/20 | 0.950 |
| SQLite FTS5 BM25 with stemming and title weighting | 19/20 | 19/20 | 0.950 |

This small, synthetic test does not establish general performance or evaluate generated answers. BM25 tied the simpler baseline. See results.txt for the recorded run. Seven automated API tests passed, including a simulated Ollama reply and a simulated outage. Live model generation was not tested during packaging.

## Retrieval design and failure analysis

1. Inspect the POST /ask handler in app.py. FastAPI validates the request. Each Markdown section is a passage in retrieval.py. The app ranks up to three passages and returns them to the JavaScript page.
2. Ask "What mapping do I change if 8080 is busy?" Neither ranker finds the correct passage. The note mentions an allocated host port, but the question uses different words.
3. Save a copy of results.txt. Add a realistic example with "8080" to the port conflict note, rerun evaluate.py and compare results. Treat this as tuning on a known example. Write fresh questions before claiming any improvement.
4. Inspect the generation prompt and how citation numbers are validated. A useful next experiment is to label each answer for factual support separately from ranking. Include questions that cannot be answered from the notes.
5. For larger collections, persist the index and refresh changed notes instead of rebuilding it on each request. The existing design keeps this small demo easy to edit.

## Scope

Keep the app on localhost. There is no authentication. Each section is limited to 2,400 characters. Use unique section headings and avoid adding private credentials. This prototype was generated with AI assistance.
