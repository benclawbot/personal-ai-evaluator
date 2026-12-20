# Personal AI Evaluator v0.1

![Personal AI Evaluator · Project House](assets/project-house-ai-cover.webp)


Portable evidence-based acceptance gate for software, images and music. No API keys or server required. The evaluator validates supplied observations; it does not independently inspect artifacts or authenticate evidence.

## Mobile / Ben
From ChatGPT or Ben with GitHub access, request the work normally. When evaluation is relevant, read AGENTS.md and policy.json, inspect the actual artifact, and evaluate against explicit task instructions first. If file execution is available, run python evaluator.py report.json. Otherwise apply the rubric manually and disclose that limitation. A repository is not a global chat hook; the agent must retrieve these instructions or receive them through its own settings.

## Testing
Run python -m unittest -v. GitHub Actions runs the same tests on pushes and pull requests. Exit codes for evaluator.py: 0 PASS, 1 FAIL, 2 INCOMPLETE.

## Reports
JSON format: {"domain":"image","overrides":[{"id":"realism","instruction":"Surreal illustration"}],"observations":{"requirements":{"status":"PASS","evidence":"Observed requested subject in supplied image","score":5}}}. This is illustrative, not actual evidence. Scores are optional and subjective unless measurable; weights are provisional. Missing evidence never passes a required criterion. Record non-applicability and why. Human acceptance is authoritative.

Keep private preferences and example artifacts private. Record only authorized, explicitly labeled feedback in benchmark/examples.json; never treat one-off overrides as permanent preferences.