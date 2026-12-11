# Follow-ups retained from the composer prototype

Status: backlog; these ideas are not implemented by the prototype-retention change.

The earlier `langchain-document-pipeline_composer` directory was reviewed before
removal. Recursive batch ingestion, Markdown section boundaries, and the missing
PDF regression test were retained separately. The remaining useful ideas are
recorded here so the duplicate directory is not needed as their only reference.

## Persist token usage in PostgreSQL

The prototype defined a `token_usage` table and SQL aggregation by model, chain,
and document. Its `track_usage` function was not wired into the processing chains.
The current `UsageTracker` keeps records only in process memory.

If durable usage history is needed, add a migration and connect persistence to
actual LLM calls while retaining the current tracker API. Preserve model, chain,
document, timestamp, and separate input/output/cache-read/cache-write token counts.
Use the current cost calculator rather than the prototype's pricing constants.

Acceptance: records survive a restart; model/chain/document summaries agree with
stored calls; database failure handling is explicit and tested.

## Add a fixed-size chunking baseline

The prototype's `fixed_chunk` split text into consecutive slices of a fixed
character count, without overlap. The current comparison script compares three
sizes of recursive splitting, rather than recursive versus fixed-size splitting.

If chunking quality is evaluated, add this simple baseline to the existing script
using the same input text and reporting comparable counts and size statistics.
Keep it an evaluation tool, not a replacement for page-aware ingestion.

Acceptance: comparisons identify strategy, chunk size and overlap, and handle
empty text and the final partial chunk.

## Evaluate actual pipeline answers

The prototype's evaluator called `query_documents` and checked expected keywords.
That is a useful smoke-test idea, but keyword presence is not RAGAS faithfulness.
The current evaluator's CLI passes `lambda q, ctx: q` to `run_ragas_evaluation`,
which returns the question instead of invoking the real RAG pipeline.

Before using evaluation scores, connect the runner to the current
`answer_question` API and pass its actual answer and retrieved contexts to the
metrics. Retain labeled datasets and reproducible output; do not transfer the
prototype's keyword ratio as a faithfulness metric.

Acceptance: a deterministic test verifies that the evaluator consumes the pipeline
answer and retrieved contexts; live runs are explicit because they may call paid
LLM services. Missing evaluation dependencies must not be reported as valid scores.
