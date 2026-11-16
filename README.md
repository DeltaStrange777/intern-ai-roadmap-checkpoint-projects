# AI + GIS Intern Roadmap: Learn & Build

Progress tracker and notes for my learn-and-build path, based on the *AI + GIS Intern Roadmap*.

**Scope:** Phases 0, 1, 2, 4 and 5

> How to use: work top to bottom. Each phase has learning objectives and one checkpoint project. Tick the box when the checkpoint works and I can demo it. Give my mentor a 5-minute demo and walkthrough after each checkpoint.

## Progress

| Phase | Topic | Status |
|-------|-------|--------|
| 0 | Foundations | Done |
| 1 | Core GIS concepts & ArcGIS Pro | Done |
| 2 | arcpy: automating GIS with Python | Done |
| 4 | LLM fundamentals & cloud APIs | Done |
| 5 | Local & open models | Done |

## Summary: what each phase is and what I did

- **Phase 0, Foundations:** Setting up a clean working environment: a cloned conda env (ArcGIS Pro's own env is locked), Git, and keeping secrets in a `.env` file. *Task:* set up a repo with `hello_world.py` and a `.gitignore` that excludes `.env`.
- **Phase 1, Core GIS and ArcGIS Pro:** The basics of GIS: vector vs raster, features and feature classes, geodatabases and projections, plus basic geoprocessing in the Pro interface. *Task:* took the Schools and Parks data into a file gdb, set the projection, ran a buffer and spatial join, and made a map layout.
- **Phase 2, arcpy:** Automating GIS work with Python instead of clicking through Pro. *Task:* `phase2.py` repeats the Phase 1 workflow in code (project, buffer, calculate a field, export to a new gdb).
- **Phase 4, LLM fundamentals and cloud APIs:** Calling large language models from Python through an API, and getting structured output a pipeline can use. *Task:* `phase4.py` sends each Texas store's attributes to two cloud models through OpenRouter and gets back a JSON classification and one-line summary.
- **Phase 5, Local and open models:** Running models on my own machine with Ollama, and understanding when local beats cloud. *Task:* `phase5.py` runs the same classification with a local model (`mistral:latest`) and compares it with the cloud models, to understand the difference between general cloud models and local models (privacy, cost, speed, hardware, capability).

---

## Repo layout

| Item | Purpose |
|------|---------|
| `.git/` | Git version control, at the top level of the folder. |
| `.vscode/settings.json` | VS Code settings for this workspace, at the top level next to `.git/`. |
| `project/` | The project folder. Holds the files below that are marked "in `project/`". |
| `project/.gitignore` | Excludes `.env`, `__pycache__/`, `*.pyc` and `.vscode/`. |
| `project/hello_world.py` | The Phase 0 "hello world" script. |
| `.env` | Holds `OPENAI_API_KEY` (an OpenRouter key), loaded with `python-dotenv`. Never committed. |
| `phase2.py` | arcpy automation of the Phase 1 workflow. |
| `phase4.py` | Feature attributes to structured JSON via OpenRouter. |
| `test_ollama.py` | Quick check that the local Ollama server responds (`qwen2.5`, "What is GIS?"). |
| `phase5.py` | Phase 4 task run on a local Ollama model (`mistral:latest`) next to the two cloud models. |

---

## Phase 0: Foundations

**Goal:** Set up a clean, professional working environment so nothing fights me later.

**Learn**
- **conda environments:** ArcGIS Pro ships a locked Python env (`arcgispro-py3`). It can't be pip-installed into, so clone it first (`conda create --clone`), then add packages to the clone. Practice activating and switching envs.
- **Git basics:** clone, commit, branch, push, and a good `.gitignore`.
- **Secrets hygiene:** keep keys in a `.env` file with `python-dotenv`; never commit them.

**Checkpoint project**
- [x] **Env + repo setup:** Clone the Pro conda env, install `requests` and `python-dotenv` into the clone, and push a "hello world" repo with a working `.gitignore` that excludes `.env`.

**Notes**
- Folder layout: `.git/` and `.vscode/` (with `settings.json`) sit at the top level next to `project/`. `project/` contains `.gitignore` (which lists `.env`) and `hello_world.py`.
- Ticked on the basis that the cloned conda env has `requests` and `python-dotenv` (the Phase 4 and 5 scripts use both alongside arcpy) and that the hello-world repo was pushed. Tell me if either isn't true yet and I'll untick it.
- Scope of `.gitignore`: a `.gitignore` inside `project/` only applies to files under `project/`. A `.env` or `__pycache__/` at the top level, or the top-level `.vscode/`, is not covered by it. Moving `.gitignore` up next to `.git/` (or adding a second one there) covers the whole repo.

---

## Phase 1: Core GIS concepts & ArcGIS Pro

**Goal:** Build the mental model first, then learn the buttons. Understand what the operations mean, not just where they are.

**Learn**
- Vector vs raster data.
- Feature = geometry (point/line/polygon) + attributes; feature class = a table of features; the attribute table.
- Geodatabase (file `.gdb`), feature datasets, and why a gdb beats loose shapefiles/GeoJSON.
- Coordinate systems & projections: geographic vs projected, and why a buffer measured in degrees is wrong (this trips up everyone, so get it solid).
- ArcGIS Pro projects (`.aprx`), maps, layers, symbology.
- Basic geoprocessing in the UI: select by attribute/location, buffer, clip, spatial join.

**Checkpoint project**
- [x] **Manual workflow:** Load raw data into a file gdb, set the correct projection, run a buffer + spatial join in Pro, and produce a clean map layout. Goal: "I understand what each operation *means*."

**Notes**
- Project: `Schools_and_Parks.gdb` in `StudentProjects\Phase1`.
- Source data: `Schools.csv` (50 rows: SchoolID, SchoolName, X, Y) and `Parks.csv` (100 rows: ParkID, ParkName, X, Y).
- Output feature classes from the manual run include `Schools1`, `School_Buffer1` and `Parks1_SpatialJoin` (with a `Parks1_JointCount` field).

---

## Phase 2: arcpy, automating GIS with Python

**Goal:** Drive geoprocessing from Python so any workflow becomes reproducible and scalable.

**Learn**
- **arcpy basics:** environment settings (`arcpy.env`), workspaces, calling any geoprocessing tool from Python.
- **Cursors:** `arcpy.da.SearchCursor` / `UpdateCursor` / `InsertCursor` (the `da` versions). This is the bread and butter.
- Working with fields & geometry: `AddField`, `CalculateField`, geometry objects.
- Reading/writing feature classes, iterating, batch processing across many datasets.
- Error handling, logging, and `arcpy.GetMessages()`.

**Checkpoint project**
- [x] **Automate Phase 1:** Write a standalone script that, for every gdb in a folder, projects it, buffers a layer, computes a field, and exports results. Same output as the manual version, fully reproducible.

**Script:** `phase2.py`. It sets `arcpy.env.workspace` to the input gdb and runs each step in turn (the steps are toggled by commenting them in and out):
1. Lists each feature class and prints its spatial reference (`arcpy.Describe`).
2. Projects every feature class with `management.Project` to EPSG:32639.
3. Buffers `Schools1` by 1000 Meters into `School_Buffer1` (`analysis.Buffer`), with `try/except arcpy.ExecuteError` and `arcpy.GetMessages(2)`.
4. Calculates `Parks1_JointCount` on `Parks1_SpatialJoin` (`management.CalculateField`, Python 3).
5. Creates the output gdb (`CreateFileGDB`) and copies every feature class into it with `CopyFeatures`.

**Notes**
- EPSG:32639 is WGS 1984 **UTM Zone 39N**. The comment in the script says "Zone 4N", which is a leftover and should be corrected.
- Buffer fails if the output name already exists. Set `arcpy.env.overwriteOutput = True` or delete the old output first.
- The script currently works on a single input gdb with hard-coded paths. To meet the "every gdb in a folder" wording, loop over `os.listdir()` / `arcpy.da.Walk` and move the paths into a config or `.env`.

---

## Phase 4: LLM fundamentals & cloud APIs

**Goal:** Demystify LLMs and learn to call them reliably from Python, with cost and limits in mind.

**Learn**
- What an LLM is (next-token prediction), tokens, the context window / context limits, temperature, and system/user/assistant messages.
- Prompt engineering basics: clear instructions, few-shot examples, role prompting.
- Calling the OpenAI API, then OpenRouter (one key, many models; great for comparison and cost control).
- Streaming responses, error handling, rate limits, and cost/token awareness (estimate what a call costs).
- Structured outputs / JSON mode: what makes an LLM usable in a pipeline rather than just a chatbot.

**Checkpoint project**
- [x] **Feature to structured AI output:** A script that takes a feature's attributes (e.g., a parcel/place), sends them to an LLM, and returns structured JSON (classification + one-line summary). Bonus: run the same prompt through OpenRouter against two models and compare.

**Docs:** [OpenAI API](https://platform.openai.com/docs) · [OpenRouter](https://openrouter.ai/docs)

**Script:** `phase4.py`
1. Loads the key from `.env` with `load_dotenv()` and creates an `OpenAI` client pointed at the OpenRouter base URL.
2. Reads each store from the `Stores` feature class (Texas, `Stores.gdb`) with `arcpy.da.SearchCursor` and builds a dict of its attributes (name, street, city, state, zip, parking, store ID, lon/lat, employees, shape).
3. `classify_feature()` sends the feature to the model as a "GIS analyst" prompt. The prompt asks for a business/land-use classification (not geometry type) plus a one-line summary, returned as JSON only.
4. Strips any code fences from the reply and parses it with `json.loads`.
5. Runs every feature through two models, `deepseek/deepseek-chat` and `qwen/qwen-2.5-72b-instruct`, and prints both results for comparison (the bonus).

**Notes**
- Cleanup: the `content = response.choices[0].message.content` line is duplicated.
- Structured output: the code strips code fences by hand. Asking for JSON mode (`response_format={"type": "json_object"}`, if the model supports it on OpenRouter) is the sturdier way, and a `try/except` around `json.loads` would handle bad replies.
- Cost and limits: every row calls two models, so the number of API calls is rows x 2. Add `response.usage` token logging, a row limit while testing, and retry/rate-limit handling.
- Naming: the variable is called `OPENAI_API_KEY` but holds an OpenRouter key. `OPENROUTER_API_KEY` would be clearer.
- The `shape` value is a geometry tuple. It is not very useful to the model and costs tokens.

---

## Phase 5: Local & open models

**Goal:** Run AI on our own hardware, which is essential when geospatial data can't leave the premises.

**Learn**
- **Ollama:** pull and run a local LLM, then hit its API endpoint (same patterns as Phase 4).
- **Hugging Face Hub** + `transformers` `pipeline()`: loading models, reading a model card.
- **Embeddings:** what a vector is and why text-to-vector enables semantic search.
- The real tradeoff, local vs API: privacy, cost, latency, capability, GPU/hardware limits.

**Checkpoint project**
- [x] **Local vs cloud:** Redo the Phase 4 task with a local Ollama model, then write a short comparison (quality, speed, cost, data privacy). The goal is the judgment to pick the right tool.

**Docs:** [Ollama](https://ollama.com) · [Hugging Face](https://huggingface.co/docs)

**Scripts**
- `test_ollama.py`: POSTs to the local Ollama endpoint (`http://localhost:11434/api/generate`) with `qwen2.5` and `stream: False` to confirm the server works.
- `phase5.py`: the Phase 4 pipeline plus `classify_feature_ollama()`, which sends the same prompt to `mistral:latest` through the Ollama API and parses the JSON reply. For each Stores feature it prints the local result and then the two OpenRouter results (`deepseek/deepseek-chat`, `qwen/qwen-2.5-72b-instruct`).

**Comparison:** done. The point was to understand the difference between general cloud models and local models: data privacy (a local model keeps data on the machine), cost, speed, hardware needs and capability.

**Notes**
- The timing code at the bottom of `phase5.py` measures nothing: it starts and stops the timer around an empty comment. Wrap each model call with `time.time()` (or `time.perf_counter()`) to get real speed numbers.
- Stray imports: `from urllib import response` and `from sympy import content` look like accidental editor auto-imports and `content` shadows a variable. They can be removed, along with the unused `requests` import if it isn't needed elsewhere. The duplicated `content = ...` line is still there too.
- Ollama supports `"format": "json"` in the request body, which makes local JSON output more reliable than stripping code fences. Adding a `timeout=` to `requests.post` avoids hangs when the server is busy.
- The same prompt is copy-pasted in both classify functions. Moving it into one shared `build_prompt(feature)` keeps the comparison fair.
- `test_ollama.py` uses `qwen2.5` while `phase5.py` uses `mistral:latest`. Pick one local model per comparison, or compare both.
