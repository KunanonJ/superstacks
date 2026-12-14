# Optional private history index

Use this format when the project permits private notes and needs a way to replay decisions across sessions. Existing ledgers and project notes work without it. Do not move real history into the plugin.

## Record one event

Use one JSON object per line, as in [the fictional export history](../examples/export.jsonl). The agent drafts each note from a verified source. The helper reads standard input and writes a summary to standard output. It never writes the notes.

| Field | Meaning |
| --- | --- |
| `project`, `topic`, `scope` | Stable labels for the project, decision and comparable situation. Choose the scope before inspecting the answer. |
| `id` | A private reference back to the original event or numbered answer. Unique within the project. Reuse it for repeated mentions of the same answer. |
| `date` | Event date in YYYY-MM-DD format. |
| `kind` | `decision` or `hold` for a direct owner response. Use `fact`, `lesson` or `outcome` for other evidence. |
| `choice` | Required only for a decision. Reuse a label only if its meaning is unchanged. |
| `summary` | Minimal safe context, statement, scope limits and reason if known. Reference related evidence by ID. |
| `supersedes` | Optional ID of the single earlier entry explicitly corrected in this scope. A decision or hold can replace another owner entry. Other entries can only replace their own kind. |

Use case-sensitive labels of 1–80 ASCII letters, digits, dots, underscores or hyphens, starting with a letter or digit. Use plain text for the summary. Keep IDs and choice labels safe to display privately. Never use a customer identifier as an ID.

Read the current private record before a change. Validate existing notes plus the proposed line together. On success, append once through the approved storage mechanism and replay from the saved record. With no storage permission, provide the proposed note in the authorized conversation only. Keep the source link usable for later verification.

## Replay the example

From this skill's folder, try the two commands below. They need only Python and the bundled example.

```sh
head -n 2 examples/export.jsonl | python scripts/recall.py demo export staff
python scripts/recall.py demo export staff < examples/export.jsonl
```

The first reports `repeated` with choice `matches`. The second reports `held` with no suggested choice. Inspect the referenced outcome and hold to understand why. The helper outputs IDs, never the summaries.

The other signals are `none` (no matching decision), `single` (one precedent) and `mixed` (different choices). Even a 4–1 split returns `mixed`. Compare the exception with today's circumstances. A current matching hold takes precedence. Corrections replace the named source regardless of line order. An invalid entry, duplicate ID with different content, broken chain, cycle or conflicting replacement exits 2. Check the original record before proceeding.

For example, suppose the founder explicitly replaces the hold with a decision to show only the current page. Record the following fictional event only in a practice copy.

```json
{"project":"demo","topic":"export","scope":"staff","id":"D3","date":"2026-06-09","kind":"decision","choice":"page","summary":"Replace the pause with a page-only preview while the full export is being repaired.","supersedes":"H1"}
```

The signal becomes `mixed`. Recommend the page-only preview during repair because the explicit temporary direction fits the current situation. Keep complete exports as the earlier goal and verify the repair before revisiting it. Do not treat the preview decision as permission to publish.

Matching is exact. An entry for a different audience will not appear. Look separately for project-wide restrictions, expired conditions, changed circumstances and relevant analogies. The helper cannot verify authorship, infer motives, determine execution authority or lift a hold.
