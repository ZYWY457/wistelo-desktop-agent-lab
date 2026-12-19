# Reading the Chinese trial records

[Back to setup](README.md) · [Ten named attempts](results.csv)

The screenshots show task, model, elapsed time, page result, assistance and manually entered cost from left to right. 通过 means pass, 未通过 means fail, 无额外帮助 means no extra help, and 超时或中断 means timeout or interruption.

## Open Skydive with DeepSeek Flash

![Five named attempts and one excluded unnamed row](images/open.webp)

Read the top five rows from bottom to top for task order. The last unnamed row is excluded. The recovery row passed at 00:44 but was interrupted. The provider total reported for the session was CNY 0.04. The manual cost cells are not verified per-task charges.

![Warning about repeated actions](images/loop.webp)

Translation: “Repeated actions detected. Please take over or rephrase.” There is no task ID. This warning cannot be assigned to the recovery row.

## OpenAI Skydive

![Five passes with no extra help](images/official.webp)

Use only the first five rows. The sixth belongs to the previous setup. Remaining allowance fell by three percentage points. The underlying model was unconfirmed. Quota and API spend have different units.

## Scope

The Chinese form accounted for 186 of the 342 seconds separating the totals. Build, approval mode and stage timings were not recorded. Both agent and model changed. The trial cannot isolate latency by component.

Subjective ratings were 3/10 for the open setup and 8–9/10 for OpenAI. Frequent approvals and cursor contention made other work difficult. OpenAI’s virtual pointer and use of empty screen space felt less intrusive. These impressions are separate from the pass counts.

[Open Skydive project notes](https://github.com/Valen-Team/open-skydive/blob/main/README.zh-CN.md) · [OpenAI desktop help](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows)
