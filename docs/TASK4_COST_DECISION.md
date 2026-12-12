# Task 4: Token Usage, Latency and Cost Decision

## Objective

Measure token usage and API latency for the Bright Future School policy Q&A application, then test a change to reduce the amount of information sent to the language model.

## Baseline

The original configuration retrieved the top 3 document chunks for each question.

- Model: `openai/gpt-oss-120b`
- Evaluation questions: 30
- Logged API requests: 24
- Average input tokens: 491.46
- Average total tokens: 636.21
- Total tokens: 15,269
- Average API latency: 0.650 seconds
- Answer accuracy: 100%
- Source accuracy: 100%
- Refusal accuracy: 100%

## Cost-saving change

I reduced `TOP_K` from 3 to 2 in `scripts/ask_policy.py`.

This means the application sends two retrieved document chunks instead of three to the language model.

## Before-and-after results

| Metric | Before: 3 chunks | After: 2 chunks |
|---|---:|---:|
| Logged API requests | 24 | 24 |
| Average input tokens | 491.46 | 394.17 |
| Average total tokens | 636.21 | 530.92 |
| Total tokens | 15,269 | 12,742 |
| Average API latency | 0.650 sec | 0.731 sec |
| Answer accuracy | 100% | 100% |
| Source accuracy | 100% | 95.45% |
| Refusal accuracy | 100% | 100% |

## Results and trade-off

Reducing the retrieved chunks lowered average input tokens by approximately 19.8% and average total tokens by approximately 16.6%.

Total token usage fell from 15,269 to 12,742 across the logged requests.

However, average API latency increased by 0.081 seconds. Source accuracy also decreased from 100% to 95.45%.

Answer accuracy and refusal accuracy remained at 100%.

## Decision

The two-chunk configuration reduces the amount of information sent to the language model and lowers token usage. However, it also causes a small reduction in source accuracy.

This experiment demonstrates a cost-versus-retrieval-quality trade-off. The two-chunk configuration is retained as an experimental optimization, but the source accuracy reduction should be monitored. For a school policy application, correct source retrieval is important, so restoring three chunks may be preferable if source accuracy is prioritized over token savings.

## Measurement notes

Token counts are taken from the Groq API usage information. API latency measures the language-model API request, not the entire application response time.

The evaluation uses 30 fixed questions. The automated answer and source checks have the limitations described in the project's evaluation documentation. Token totals are used as a cost proxy; no monetary API cost is claimed.
