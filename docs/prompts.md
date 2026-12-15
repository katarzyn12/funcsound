# Prompt History

Project: `funcsound`, a Python package that converts mathematical functions and real time series into sound.
Assistant: Claude (chat and coding agent). The work was done over several conversations.

The prompts below are structured English formulations of the requests that were made.

Each entry lists: the prompt, what the assistant produced, and the corrections that followed.

---

## Prompt 1. Initial idea and division of work

**Prompt**

> I need to create a library (Nykytiuk, Koshlan, SA-21) that converts graphs of mathematical functions into sound waves and musical sequences.
> Split the work between two people and tell me step by step what to do and how.

**Result**

- A split of the package into an audio part (parser, sampling, waveform, pitch, WAV output, ADSR, harmonics, FFT) and a music/interface part (scales, notes, MIDI, plots, CLI).
- A step-by-step plan for each person, including the Git workflow with branches and pull requests.

**Corrections**

- None.

---

## Prompt 2. Step 0: project setup

**Prompt**

> Explain step 0: how to do it.

**Result**

- Instructions for the initial setup: the repository, branches, a virtual environment, `pyproject.toml`,
  and the shared `types.py` contract (the `Curve` and `Note` data types that both team members rely on).

**Corrections**

- None.

---

## Prompt 3. Cloning the repository

**Prompt**

> Where and how do I clone this? Let's do it in the folder `python_labssmp`.

**Result**

- Clone instructions for three environments: the terminal, VS Code and GitHub Desktop.

**Corrections**

- None.

---

## Prompt 4. Explain how the conversion works

**Prompt**

> Explain how it works and how a mathematical function is turned into sound.
> Walk me through each mode of the library so that I can explain it at the defence.

**Result**

- An explanation of the pipeline: formula, sampled curve (`x`, `y`), then audio or notes.
- Three modes:
  - `wave`: one period of the graph is used as the waveform, which defines the timbre;
  - `sweep`: the function value controls the pitch, so the tone glides along the graph;
  - `melody`: the values are quantised to notes of a chosen scale and saved as MIDI.
- Supporting ideas: sampling rate, normalisation, ADSR envelope, harmonics, FFT spectrum.

**Corrections**

- None.

---

## Prompt 5. Role, goal and requirements

**Prompt**

> Act as a professional Python developer and help me create a library.
> Topic: development of the Python package `funcsound` for sonification of function graphs and real time series.
> I already have a large part implemented, but it barely meets the course requirements, so it must be reworked.
> The topic has been approved by the instructor. The requirements document is attached (`Вимоги до здачі РР.pdf`).
> Follow it strictly: specification file, input validation in every function and method, OOP combined with functional style,
> numpy / scipy / pandas / matplotlib, custom generators and decorators, full docstrings with examples,
> an English README with a separate header, a LICENSE file, a Jupyter notebook on real data, and a report.

**Result**

- A requirements checklist and a gap analysis of the existing project.
- A proposed architecture: a `Curve` class, a `Sonifier` class, a validation decorator, a note generator, pandas input.

**Corrections**

- The architecture was treated as a draft: the team makes architectural decisions, the AI only generates code.

---

## Prompt 6. Review the repository and rework it

**Prompt**

> Review the repository https://github.com/katarzyn12/funcsound.git and tell me what is already done.
> Then rework the project to satisfy every requirement from the attached document.
> Keep all existing features (waveform, pitch sweep, harmonics, ADSR, FFT spectrum, notes, MIDI, plots, CLI, playback).

**Result**

- Review: 21 passing tests, but no OOP, no pandas, no docstrings, validation in only a few modules.
- Reworked code with input validation, docstrings with doctest examples, pandas loading,
  a generator for notes, `SPEC.md`, `LICENSE`, an English README, a notebook with real data, a report.

**Corrections**

- Docstring examples that failed under doctest were fixed.
- Generator arguments are now validated eagerly, not at the first `next()`.
- The README header and the report were adjusted to the requirements.

---

## Prompt 7. Real-data example: Bitcoin price from the beginning to sound

**Prompt**

> Create a usage example on real data, as a Jupyter notebook (`.ipynb`).
> Take the Bitcoin price history (BTC/USDT, 30-minute candles) that I already used in my lab work
> and sonify the whole series from the very beginning: load it with pandas, turn it into a `Curve`,
> plot it, convert it to sound, save WAV and MIDI files, and add a short explanation of the results.
> Put the dataset into the repository with a note about its source.

**Result**

- The notebook `examples/real_data.ipynb`: loading the data with pandas, building a curve from the price column,
  plotting, sonification (pitch sweep and melody), saving audio and MIDI, short conclusions.
- The dataset in `examples/data/` with a `SOURCE.txt` file describing where it came from.

**Corrections**

- None.

---

## Prompt 8. README

**Prompt**

> Create the `README.md` for the project according to the requirements.
> It must start with a separate header (course name, topic of the work, names of the team members and the group),
> and everything after the header must be in English:
> description and purpose, main features, installation, usage examples, project structure, tests, license.

**Result**

- A README with a Ukrainian header block followed by English sections: purpose, the three modes (`wave`, `sweep`, `melody`),
  installation, Python and command-line examples, structure, tests and license.

**Corrections**

- The first README was fully in Ukrainian and had no separate header; it was rewritten to follow the requirement.

---

## Prompt 9. Fix the test environment

**Prompt**

> I ran `python -m pytest -q` and got `ModuleNotFoundError: No module named 'pandas'`.
> Here is the terminal output. What should I do? Give me one command at a time.

**Result**

- Diagnosis: the active `.venv` was not the one with the dependencies installed.
- Fix: `pip install -e .` and `pip install pytest` inside the active environment.

**Corrections**

- After the fix: `95 passed, 1 skipped`.

---

## Prompt 10. Git workflow

**Prompt**

> Guide me through committing and publishing the changes, one terminal command at a time:
> create a branch, unpack the fixes, check `git status`, run the tests, commit, push, open a pull request, merge, update `main`.

**Result**

- Branch `fixes-requirements`, commit, push, pull request, merge after a green CI run.

**Corrections**

- None.
