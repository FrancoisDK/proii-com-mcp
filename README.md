# PRO/II COM MCP

An MCP server for inspecting PRO/II simulation file sets, extracting data through
the supplied Windows COM examples, storing results in SQLite, and reading
section-based Markdown generated from the supplied PDF manuals.

## Requirements

- Windows with a registered SimSci PRO/II COM server.
- Python 3.10 or later.
- The `.pr1`, `.pr2`, and `.pr3` files must have the same base name and be in the
  same directory.

## Install

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[docs,dev]"
```

Set `PROII_COM_DB_PATH` to choose the SQLite database location. By default the
database is `%LOCALAPPDATA%\proii-com-mcp\simulations.sqlite3`.

## Convert PDF manuals

```powershell
proii-com-convert-manuals
```

The converter reads PDF bookmarks with PyMuPDF, falls back to printed TOC
leaders/page numbers when bookmarks are absent, splits each document into its
top-level TOC sections, and splits sections longer than 60 pages at their
immediate child TOC entries. Docling 2 converts each resulting section using
accurate table-structure recognition. Output is written to `docs\markdown\`; the
`manifest.json` records the TOC source, original page ranges, detected table
counts, dropped header-only tables, merged page-split tables, and section slugs.
Use `--force` to replace previously generated files.

## Web UI

A browser console ships with the server. It is a thin client over the same MCP
tools, so anything the UI does is also available to any MCP client.

```powershell
python -m pip install -e ".[web]"
proii-com-web
```

Then open <http://127.0.0.1:8765>. Set `PROII_WEB_HOST` and `PROII_WEB_PORT` to
change the bind address.

The FastAPI app serves two things:

- `/mcp` — the MCP streamable-HTTP endpoint, for external MCP clients.
- `/api/*` — REST endpoints used by the browser. Each one opens a real MCP
  session and calls the corresponding tool, so the UI exercises the same tool
  surface rather than a parallel implementation.

Views: **Extract** (inspect a triplet, choose categories, watch progress),
**Runs** (list, delete, prune), **Compare** (diff two runs of one case),
**Query** (drag-and-drop builder plus raw SQL), **Stream lookup** (read one
stream live and choose its units), **Manuals** (search and read
converted documentation), and **Tools** (the live MCP tool and resource
inventory).

### Comparing runs

The **Compare** view answers "what did my input change move?". Pick a case, a
baseline run, and a candidate run; the view lists every object that appeared or
disappeared and every attribute that changed, sorted largest-first by relative
change.

```text
Kind      Object   Attribute                                  Change
changed   HX1      DutyCalc                                   -28.0%
changed   PROD     stream/Total Stream Properties/Temperature  +12.2%
```

Only runs of the **same case** can be compared. The case picker lists a case
only when it has at least two completed runs, so extract the same `.pr1` again
after editing it. Turn off **Reuse identical run** on the Extract view if the
file itself did not change.

Numbers are compared with a relative tolerance of 1e-9, so last-bit float
noise between two runs of an unchanged case is not reported as a change.

### Query builder

The Query view has two tabs. **Builder** lets you drag fields from a palette into
Select, Filter, and Sort dropzones; **SQL** is the raw editor.

The browser never sends SQL from the builder. It posts a structured spec and
[`query_builder.py`](src/proii_com_mcp/query_builder.py) compiles it:

```json
{
  "table": "extracted_objects",
  "fields": ["category", "object_name"],
  "filters": [{"field": "category", "operator": "eq", "value": "streams"}],
  "sort": [{"field": "object_name", "direction": "asc"}],
  "limit": 100
}
```

Every identifier is validated against a fixed catalog and every value is bound as
a parameter, so a field name or value cannot inject SQL. Aggregates (`count`,
`sum`, `avg`, `min`, `max`) and `group_by` are supported.

Result cells render as badges for known enumerations (`completed`, `streams`,
`mol%`, ?) and as scaled bars for percentage columns.

Example MCP client configuration for the HTTP endpoint:

```json
{
  "servers": {
    "proii-com": {
      "type": "http",
      "url": "http://127.0.0.1:8765/mcp"
    }
  }
}
```

## UI/UX design MCP (optional)

A design-knowledge MCP server is installed at `C:\code\tools\ui-ux-design-mcp`
for consulting WCAG rules and design tokens while working on the UI.

It is a Node stdio process, so it cannot be mounted into this server's HTTP
transport. Instead it is **proxied**: two tools are registered here and forward
to it.

| Tool | Purpose |
| --- | --- |
| `design_availability` | Report whether Node and the design server were found, and why not if they were not. |
| `design_assistant` | Call one design tool. Pass `tool` (one of the five names below) and `arguments` (that tool's own argument object). |

```jsonc
// design_assistant
{ "tool": "get_accessibility_checklist", "arguments": { "component": "button" } }
```

Each call opens a short-lived stdio session. That costs a few hundred
milliseconds but avoids holding an anyio task group open across FastMCP's
request tasks. Failures come back as `{"error": ...}` data rather than raising,
so a missing Node install never breaks the rest of the server.

Override the locations with `PROII_DESIGN_MCP_NODE` and
`PROII_DESIGN_MCP_SCRIPT`.

Node.js is not on `PATH` system-wide, so the portable build is used:

```powershell
$node = "C:\code\tools\node-v22.14.0-win-x64\node.exe"
& $node "C:\code\tools\ui-ux-design-mcp\dist\index.js"
```

It exposes five tools: `search_design_knowledge`, `get_design_principles`,
`get_design_patterns`, `get_design_tokens`, and `get_accessibility_checklist`.

To register it with an MCP client:

```json
{
  "servers": {
    "uiux": {
      "type": "stdio",
      "command": "C:\\code\\tools\\node-v22.14.0-win-x64\\node.exe",
      "args": ["C:\\code\\tools\\ui-ux-design-mcp\\dist\\index.js"]
    }
  }
}
```

Valid `component` values for `get_accessibility_checklist` are `button`,
`form`, `modal`, `navigation`, `images`, `color`, `keyboard`, and `general`.
An earlier hang on `keyboard` no longer reproduces.

### Accessibility of this UI

The interface was audited against the WCAG AA rules from that server:

- All text meets 4.5:1 contrast (`--text-faint` was lightened from `#6b7686`
  to `#8b95a5` to fix three failures).
- Palette fields are keyboard operable: `Tab` to focus, `Enter` or `Space` to
  add a field to Select. Drag-and-drop is an enhancement, not the only path.
- Every focusable element has a 2px `:focus-visible` outline.
- Table headers carry `scope="col"`.
- `prefers-reduced-motion` is honoured.

## MCP tools

- `inspect_simulation`: check the input and required companion files. Pass
  `probe_com: true` to also ask PRO/II whether it can actually open the case.
- `start_extraction`: start a separate worker process and return a run ID.
- `get_extraction_status` / `cancel_extraction`: monitor or cancel the worker.
- `list_simulation_runs`: list persisted run metadata as
  `{"runs": [...], "run_count": n}`.
- `query_simulation_db`: run a bounded, read-only SQLite `SELECT` or `WITH`.
- `delete_simulation_run` / `prune_simulation_runs`: remove runs and reclaim space.
- `compare_simulation_runs`: diff two runs of the same case. Returns added and
  removed objects plus attribute deltas sorted by relative change. Pass
  `category` to restrict the comparison, and `limit` to bound the result.
- `list_manual_sections` / `get_manual_section`: discover and read converted
  manual sections.
- `search_manual`: retrieve a few ranked, concise manual excerpts before loading
  full sections.

Extraction copies the complete source triplet into a temporary working directory
before opening it through COM, so PRO/II cannot modify the user's originals.
Extraction runs in a separate process. Cancellation first requests a graceful
stop, then terminates that worker after two seconds if a COM call is blocked.
This keeps the MCP server responsive; it does not forcibly kill unrelated or
already-running PRO/II processes.

Resources:

- `proii://database/schema`
- `proii://manuals`
- `proii://manual/{manual}/{section}`

Configure the MCP client to launch `proii-com-mcp` using the project virtual
environment. COM extraction is Windows-only; manual conversion and SQLite
inspection do not require a running PRO/II instance.

Example VS Code MCP entry:

```json
{
  "servers": {
    "proii-com": {
      "type": "stdio",
      "command": "C:\\code\\proii-com-mcp\\.venv\\Scripts\\proii-com-mcp.exe",
      "args": []
    }
  }
}
```

The default extraction categories are streams, components, thermodynamics,
calculators, pumps, compressors, flash units, columns, heat exchangers, and
calculation sequence. `start_extraction` can restrict a run to selected
categories.

## Verifying a case

File checks cannot detect a stale or mismatched triplet. A case whose `.pr1` and
`.pr2` come from different saves has a complete, correctly sized file set, yet
`OpenDatabase` still returns `None` and extraction fails with a message about
PRO/II versions.

`inspect_simulation` with `probe_com: true` resolves this: it copies the triplet
to a temporary directory, opens it through COM, and reports whether PRO/II
accepted it. The probe takes about a second and never touches the source files.

```json
{ "pr1_path": "C:\\cases\\MK1CSOR.pr1", "probe_com": true }
```

The result gains a `com_probe` field:

```json
{ "readable": false, "detail": "... during OpenDatabase: returned None after 3 attempt(s) ..." }
```

When the probe reports `readable: false`, `complete_triplet` becomes `false` and
an error explains that the case must be re-saved from PRO/II. In the web UI this
is the **Verify with PRO/II** button.

## SQLite layout

- `simulation_runs`: source triplet paths, SHA-256 fingerprint, lifecycle, and
  timestamps. `status` is constrained to `running`, `completed`, `partial`,
  `failed`, or `cancelled`.
- `extracted_objects`: JSON payloads keyed by run, category, and object name.
- `components`: component metadata (SimSci name, molecular weight, carbon
  number) stored once per run.
- `stream_compositions`: stream composition percentages keyed by run, stream,
  phase (`Total`/`Vapor`/`Liquid`), basis (`mol%`/`wt%`/`LV%`), and component.
  Zero percentages are not stored — a missing row means the component is absent
  from that phase and basis.
- `extraction_warnings`: category-specific errors that did not prevent other
  extractors from running.

Composition is normalized rather than embedded in the stream payload. The
extractor repeats the full component list once per phase and per basis, which
made composition roughly 93% of every stream payload; storing it once per run
cut a 70 MB database to 15 MB with no data loss.

Query composition with plain SQL:

```sql
SELECT component_name, percentage
FROM stream_compositions
WHERE stream_name = 'HDSF' AND phase = 'Total Composition' AND basis = 'mol%'
ORDER BY percentage DESC;
```

### Multiple cases in one database

Every table is keyed on `run_id` first, so any number of simulations can share
one database. The same stream or component name in two cases stays distinct:

```sql
SELECT r.source_stem, o.object_name,
       json_extract(o.payload_json, '$.stream."Total Stream Properties"."Total Mass Rate"') AS mass
FROM extracted_objects o
JOIN simulation_runs r USING(run_id)
WHERE o.object_name = 'ACI1'
ORDER BY r.source_stem;
```

### Run reuse and maintenance

`start_extraction` reuses an existing run when the same simulation (identical
SHA-256) was already extracted with the requested categories, so repeated runs
do not duplicate data. Pass `reuse_existing: false` to force a fresh run.

- `delete_simulation_run`: remove one run and everything that references it.
- `prune_simulation_runs`: drop failed runs and superseded duplicates, then
  `VACUUM` to reclaim space.

Databases created by schema version 1 are migrated automatically on first use:
composition blobs are moved into the normalized tables and the payloads are
rewritten without them.

The legacy extractors are loaded from `docs\python code examples` and normalized
into the common schema. The source examples are retained for traceability.
For example, query extracted stream records with:

```sql
SELECT object_name, payload_json
FROM extracted_objects
WHERE run_id = 'RUN_ID' AND category = 'streams';
```

## Command line

The same tools the MCP server exposes are available as a `proii` command, so a
lookup can run from a terminal or a script without a running server.

```powershell
python -m pip install -e .
proii stream C:\cases\plant.pr1 R1IN --units kPa=bar --units K=C --units kg/s=t/d
proii objects C:\cases\plant.pr1 Stream
proii convert 1 m3/s ft3/h
proii units mass_rate
proii doctor
```

- `stream` reads one stream. `--units FROM=TO` converts values and may be
  repeated. `--report` writes an HTML report instead.
- `objects` lists every object of a class in a case, such as its streams.
- `compare` compares two extraction runs. `--report` writes an HTML report.
- `units` lists the unit families, or the units in one family.
- `convert` converts one number between two units of the same quantity.
- `doctor` checks the environment: COM registration, `TMP`, whether a server
  is running and has the current unit table, stray PRO/II processes, leftover
  lookup folders, and whether `git` is on `PATH`.
- `serve` starts the web and MCP server. `--port` and `--host` choose the
  address, `--detach` runs it in the background, and `--reload` restarts it
  when the package changes.

Add `--json` before the subcommand to print any result as JSON, for piping
into another program.

### Shell completion

Completion suggests case names, the streams of a case, unit symbols and unit
families. Register it once per shell:

```powershell
# PowerShell, in $PROFILE
proii completion-script powershell | Out-String | Invoke-Expression
```

```bash
# Bash, in ~/.bashrc
eval "$(proii completion-script bash)"
```

## Development

```powershell
python -m pytest
python -m ruff check src tests scripts
```

### Git hooks

Hooks run before every commit: `ruff`, the unit tests including the pint
check, a check that the generated catalog is consistent, and the full test
suite. Install them once:

```powershell
python -m pip install -e ".[dev]"
pre-commit install
pre-commit install --hook-type post-commit
```

The `post-commit` hook restarts a running server when a package file is
committed, so it never keeps serving old code. Each hook names the stage it
runs at, because a hook with no stage runs at every stage and so would run
twice. Run every hook on every file without committing with
`pre-commit run --all-files`.

The hooks run the interpreter named by `PROII_PYTHON`, or the project's
`.venv`. Set `PROII_PYTHON` if your development environment is elsewhere.
