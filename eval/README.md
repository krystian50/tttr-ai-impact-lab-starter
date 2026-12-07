# eval/

Review phase. How you measure whether a change made the prototype better.

- `eval/cases/`: 20 to 30 golden cases. Each one is an input and the answer you expect. Include cases where the right answer is "I don't know", and cases in each language your users write in.
- `eval/results/`: what each run produced: pass rate and cost per call, with the date.

Ask Claude Code to write the eval script for your stack. Rerun it after every change.

Example case (`eval/cases/001.json`):

```json
{
  "id": "001",
  "input": "…what a user would type or upload…",
  "expected": "…what a correct answer must contain…",
  "notes": "Why this case matters"
}
```
