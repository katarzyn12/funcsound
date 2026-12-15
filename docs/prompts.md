# Prompt history

English translation of the prompts given to the AI assistant while the package was planned, built and reviewed.
The originals are in Ukrainian and are reproduced in the coursework report (section 3.1). Terminal output that was pasted into the conversation is omitted.

## Prompts

| # | Prompt (translated) | Result |
|---|---|---|
| 1 | I need to create a library (Nykytiuk, Koshlan, SA-21) that converts graphs of mathematical functions into sound waves and musical sequences. Split the work between two people and tell me step by step what to do and how. | Plan with three modes (waveform, pitch sweep, melody), a split of modules between two authors, a repository layout and a schedule. |
| 2 | Explain step 0: how to do it. | Repository, branches, virtual environment, pyproject.toml and the shared types.py contract. |
| 3 | Where and how do I clone this? ... Let's do it in the folder python_labssmp. | Clone instructions for the terminal, VS Code and GitHub Desktop. |
| 4 | Can I do this for her myself, or not? ... Can the branch be renamed to dev-nykytyuk? | Separation of what one author can prepare for the other from what only she can do; branch rename commands. |
| 5 | Stop, but is that all? | A table of what was still missing; the claim that sympify is safe was corrected. |
| 6 | Let's finish the additional features. | Input validation, ADSR envelope, harmonics, FFT spectrum and tests. |
| 7 | Now send what my partner must do from start to finish. How do I check she did it? | A full instruction for the second author and a checklist for reviewing her branch. |
| 8 | (terminal output with ModuleNotFoundError) ... Save modified buffer ... it does not respond. | Diagnosis that the branches were not merged yet; local merge for testing; how to leave the Pico editor. |
| 9 | Can't I review her work myself? How do I sign her merge? | Pull Request review, merge commit instead of squash, Co-authored-by trailer. |
| 10 | Maybe we do the optional part? What are CI and the badge for? | GitHub Actions workflow, status badge, optional playback with sounddevice. |
| 11 | What do I do at the defense at all? I will study everything I did; describe it in maximum detail. | Defense outline and a module-by-module study guide with self-check questions. |
| 12 | (requirements PDF uploaded) Review the requirements in maximum detail and say what must be fixed and what does not comply. The topic is approved; everything else must be redone. | A compliance table and a rework plan: spec file, validation everywhere, OOP, decorator, generator, pandas, docstring examples, license, README header, notebook, report. |
| 13 | Check whether the updated project meets all requirements. I updated everything there; can't you check it? | The repository was cloned and audited: test run, docstring and validation scan, notebook, report formatting. |
| 14 | Is this control example suitable, and how do I explain that I implemented it? | Assessment of the BTCUSDT example and guidance for explaining the work honestly. |
| 15 | Let's fix all of this (prompt history, README header, docstring examples, validation in generators, figures and spacing in the report). | This pass: runnable doctest examples, eager validation in generators, README header, report title page, indentation, regenerated Appendix A, and this prompt history. |

## Corrections made during the work

| # | Problem | Correction |
|---|---|---|
| 1 | Shell comments with # inside pasted commands broke zsh. | Commands were reissued one per line without comments. |
| 2 | git reset --hard was advised before the merge was verified, so the merge result was lost. | The merge was repeated and verified: 19 tests passed and the CLI worked. |
| 3 | A pull request was reported as merged without confirmation. | The test count (20 instead of 21) showed it was not merged; corrected. |
| 4 | sympify was first described as safe. | Corrected: it uses eval internally, so the package is for trusted formulas; this is stated in README and SPEC. |
| 5 | The audit script treated :: example blocks as missing because it searched only for >>>. | The finding was clarified and the examples were rewritten as runnable doctests using temporary files. |
| 6 | iter_samples and iter_notes validated arguments only on the first next(). | Validation now runs at call time while generation stays lazy; tests/test_generators.py was added. |
| 7 | The report title page had a wrong course name, a wrong first name and no group. | Corrected to the right course name, both authors and group SA-21. |
| 8 | Appendix A did not match the current package source. | Appendix A was regenerated from the repository files. |
