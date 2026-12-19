# Desktop agent lab · Five Windows tasks

[中文说明](README.zh-CN.md) · [Trial data](results.csv) · [Evidence and limitations](evidence.md)

A single-file browser exercise for measuring two outcomes separately. Did the page accept the result? Did the agent finish without extra help?

## Run it locally

Download the repository as a ZIP and extract it. Open one of the following files in a browser. GitHub may show the HTML source instead of running it.

- [English edition](Wistelo-Skydive-Test-en.html) — English prompts, controls, feedback and CSV headers. Task 2 intentionally keeps two Chinese strings. Copy the prompt as written. No translation or Chinese keyboard is required to give it to an agent.
- [Chinese original tasks](Wistelo-Skydive-Test.html) — use this edition to reproduce the recorded conditions. Both working copies enable CSV export after the first saved result. Validation rules are unchanged.

No installation, server or API key is needed for the page. The agent runs separately. Close private windows and share only the test area. A remote vision model can receive screenshots.

1. Copy a prompt and click **Start task**. Paste it into the agent. Use screen interaction only.
2. Stop the agent before clicking **Finish and check**. Timing includes paste and approvals. Two minutes is a reminder.
3. Record the model, assistance and notes. Routine approval alone is allowed. Mark interruptions even when the page passes.
4. Save and export before refreshing. Leave unknown per-task charges blank. Keep English and Chinese runs separate.

## What each task catches

| Task | Failure a final screenshot might miss |
| --- | --- |
| Quote lookup | A wrong row selected before the right one |
| Chinese entry | An unsaved draft or extra punctuation |
| Preferences | Renewal switched off and back on |
| Annual price | An annual-only plan passing a monthly price comparison |
| Recovery | Choosing backup seats before encountering the shortage |

## Recorded run · Chinese edition only

| Setup | Seconds | Page passes | Independent |
| --- | ---: | ---: | ---: |
| Open Skydive + DeepSeek Flash | 372 | 2/5 | 1/5 |
| OpenAI Skydive | 30 | 5/5 | 5/5 |

One individual designed and ran five simulations on one Windows PC on 19 December 2026. The results describe that session only. No English agent results are claimed.

Run **python summarize.py** from the extracted folder to recompute the table from the ten named attempts. Python 3 is optional and only used for this summary. The supplied CSV is a transcription. New browser exports have additional fields and a different schema.
