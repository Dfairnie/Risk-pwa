# CLAUDE.md — Risk-PWA

This file provides AI assistants with an accurate, up-to-date guide to this codebase.

---

## Project Overview

**Risk-PWA** is a Supply-Chain Risk Quick-Check tool built as a Progressive Web App (PWA). It lets users assess the risk of a multi-leg shipment route by inputting load value, number of legs, country locations, and transportation modes. It calculates and displays a 0–100 risk score.

The application is intentionally minimal: a single Python file running on Streamlit.

---

## Technology Stack

| Layer | Technology |
|---|---|
| Language | Python 3 |
| Web Framework | [Streamlit](https://streamlit.io/) |
| Deployment Target | Streamlit Cloud or any environment that can run `streamlit run` |
| Package Management | None declared (only `streamlit` is required) |
| Build System | None |
| Testing | None |

---

## Repository Structure

```
Risk-pwa/
├── App.py          # Entire application — data tables, UI, and risk logic
└── README.md       # Minimal project description (2 lines)
```

There are no subdirectories, no configuration files, and no build artifacts.

---

## Running the Application

```bash
pip install streamlit
streamlit run App.py
```

The app opens in the browser at `http://localhost:8501` by default.

---

## Application Architecture

### Entry Point

`App.py` is the sole source file and contains three logical sections:

1. **Page config** (lines 3–9) — Streamlit page metadata, layout, and PWA-friendly settings.
2. **Risk data tables** (lines 11–41) — Two hardcoded dictionaries:
   - `COUNTRY_RISK` — maps country/region name (lowercase string) to a 1–5 integer risk score.
   - `MODALITY_FACTOR` — maps transport mode (`"air"`, `"sea"`, `"land"`) to a float multiplier.
3. **UI + calculation logic** (lines 43–103) — Direct Streamlit widget calls and the risk score formula.

### Risk Calculation Formula

```
geo_score      = max(COUNTRY_RISK.get(loc, 3) for each leg)
stop_penalty   = (num_legs - 1) × 0.25 × 5        # penalises extra stops, 0–5 scale
modality_mult  = max(MODALITY_FACTOR.get(mode, 1.0) for each leg)
value_severity = min(5, max(1, value_usd / 1_000_000))

raw   = (geo_score + stop_penalty) × modality_mult + value_severity × 0.3
score = min(100, raw × 20)
```

Unknown countries default to risk level 3 (medium). Unknown modes default to multiplier 1.0.

### Risk Bands

| Score | Colour | Band |
|---|---|---|
| < 33 | Green | Low |
| 33–65 | Yellow | Medium |
| ≥ 66 | Red | High |

### Transport Mode Multipliers

| Mode | Multiplier |
|---|---|
| Air | 0.7 (lowest risk) |
| Sea | 1.0 (baseline) |
| Land | 1.4 (highest risk) |

### Country Risk Levels

| Level | Examples |
|---|---|
| 1 – Very Low | Germany, USA, UK, Singapore, Japan, Australia |
| 2 – Low-Medium | Spain, Poland, UAE, Malaysia, Thailand |
| 3 – Medium | China, India, Brazil, Mexico, Turkey, Egypt |
| 4 – High | Russia, Iran, Nigeria, Pakistan, Myanmar |
| 5 – Extreme | Somalia, Afghanistan, Yemen, Syria, North Korea |

---

## State Management

Streamlit manages widget state automatically via `key` parameters. Per-leg inputs are keyed `loc_0`, `loc_1`, … and `mod_0`, `mod_1`, …. There is no external state library, no persistent storage, and no session database — all state is ephemeral within a single browser session.

---

## Coding Conventions

- **File naming:** Title-case for the entry point (`App.py`); the project contains only one file.
- **Constants:** `UPPER_SNAKE_CASE` (e.g., `COUNTRY_RISK`, `MODALITY_FACTOR`).
- **Variables:** `snake_case` (e.g., `value_usd`, `n_legs`, `geo_score`).
- **Dictionary keys:** lowercase strings with spaces (e.g., `"united kingdom"`, `"south korea"`).
- **Defaults for unknown inputs:** geography defaults to `3` (medium), modality to `1.0`.

---

## PWA Behaviour

The app is designed for mobile-first use:
- `layout="centered"` and `initial_sidebar_state="collapsed"` reduce visual noise on small screens.
- After calculating a score, a caption prompts: *"Long-press → Add to Home Screen"*, enabling PWA installation on iOS/Android.
- No service worker or web manifest is explicitly managed — Streamlit Cloud handles those when configured.

---

## What Is Not Present (Known Gaps)

| Item | Status |
|---|---|
| `requirements.txt` / `pyproject.toml` | Missing — add `streamlit` with a pinned version |
| `.streamlit/config.toml` | Missing — useful for theme and server settings |
| Tests | None — the risk formula is untested |
| CI/CD pipelines | None |
| Error handling / input validation | Minimal — unknown countries silently default to risk 3 |
| Multi-page routing | Not used (`pages/` directory does not exist) |
| External data source | All risk data is hardcoded in `App.py` |

---

## Git Workflow

- **Primary branch:** `master`
- **Claude session branches:** prefixed `claude/` (e.g., `claude/claude-md-mmc9d5v1rdnhdjrx-Jwgtf`)
- Commit messages follow a simple imperative style (e.g., `Update App.py`, `Create App.py`).
- There is no PR template, branch protection, or required reviewers currently configured.

---

## Guidance for AI Assistants

- **The entire app lives in `App.py`.** Read it before making any changes.
- **Do not create a separate backend or API** — the Streamlit model is intentionally self-contained.
- **When adding countries**, append them to the correct risk-level block in `COUNTRY_RISK`, using a lowercase string key with spaces.
- **When modifying the formula**, update the comment block and the `Breakdown` expander text to stay in sync.
- **Avoid adding files** unless the task genuinely requires it (e.g., a `requirements.txt` or test file). Keep the repo lean.
- **There are no tests.** If you add logic worth testing, add a `tests/` directory with `pytest` and a `requirements-dev.txt`.
- **The app has no linter config.** Follow PEP 8 style and keep lines under 100 characters.
- **Note the trailing artefact on line 103** (`streamlit as st`) — this appears to be a copy-paste error in the original file and should be removed when editing `App.py`.
