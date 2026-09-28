# Legion Script AI Starting Point

This repository is a starting point for using a coding LLM/agent (like opencode,
Claude Code, Cursor, or a local model with repo access) to **create new scripts** or
**convert existing scripts** into the Legion Scripting API — an IronPython scripting
system for an FNA game.

The repo gives the model the context it needs: the full Legion API reference and
documentation for the other scripting systems you might be converting from.

## What's in here

| Path | Purpose |
| --- | --- |
| `API.md` / `API.py` | Full Legion Scripting API reference and autocomplete stub |
| `CLAUDE.md` / `AGENTS.md` | Guidelines the LLM follows when converting/creating scripts |
| `assistantdocs/` | Docs for source scripting systems (Razor Enhanced, Razor CE, UOSteam, etc.) |
| `converted/` | Output folder — finished scripts go here, one subfolder per script |

The `CLAUDE.md` / `AGENTS.md` files tell the LLM to read `API.md`, `API.py`, and the
`assistantdocs/` folder on its own, so you don't need to paste them into the chat.

## Requirements

- An LLM with access to this repository, e.g. a coding agent (opencode, Claude Code,
  Cursor, etc.) opened **in this repo**.
- Git and a text editor.

## How to use an LLM with this repo

### 1. Open the repo with your LLM

Point your coding agent (opencode, Claude Code, etc.) at this folder and let it work.
The agent reads `CLAUDE.md`/`AGENTS.md` automatically, which point it at `API.md`,
`API.py`, and `assistantdocs/`. Just describe what you want and let the agent find the
docs it needs.

### 2. Pick your task

- **Convert an existing script** — put/provide a script from another system
  (Razor Enhanced, Razor CE, UOSteam, EasyUO, etc.) and ask the model to convert it.
- **Create a new script** — describe what the script should do and ask the model to
  write it using the Legion API.

### 3. Prompt the model

Be specific and give it the source material. Examples:

> Convert the ClassicAssist script below to Legion Scripting. Preserve its behavior,
> use only methods found in `API.md`, and put the result in
> `converted/<script-name>/<script-name>.py`. Also write `instruction.md` and
> `problems.md`.

> Write a new Legion script that loots corpses within 2 tiles and drops items I don't
> want. Follow the guidelines in `CLAUDE.md`.

Good prompts tell the model:
- Which scripting system / script you are converting.
- That it must use methods from `API.md` / `API.py`.
- Where to place the output (`converted/<script-name>/`).
- That it should also produce `instruction.md` and `problems.md`.

### 4. Review the output

The model should create a folder under `converted/` (e.g.
`converted/loot-script/`) containing:

```
converted/<script-name>/
├── <script-name>.py   # the Legion script (starts with `import API`)
├── instruction.md     # overview + how to use the script
└── problems.md        # anything unsure/not convertible
```

Always review the generated script before running it in game. Double-check:
- Method names and signatures exist in `API.md` / `API.py`.
- `API.Pause` is in **seconds** (many source systems use milliseconds).
- Loops use `while not API.StopRequested:`.
- Only use `SharedVar` when state is shared between scripts; use plain Python variables
  otherwise, and `PersistentVar` only when data must survive restarts.
- `API.ProcessCallbacks()` is called only when click callbacks were registered with
  `API.AddControlOnClick()`.

### 5. Iterate

If something is wrong or missing, tell the model what to fix and ask it to update the
files in place. Point it at `problems.md` for anything it already flagged as uncertain.

## Tips for better results

- Keep the task focused — one script per conversion.
- Give the model the exact source script rather than a summary.
- Ask it to cite the API methods it used so you can verify them.
- If your source system's docs already exist in `assistantdocs/`, mention it, e.g.
  "the UOSteam docs are in `assistantdocs/UOSteam_Documentation.md`".
- Start a fresh conversation (or clear context) between unrelated scripts to avoid
  the model mixing details.
