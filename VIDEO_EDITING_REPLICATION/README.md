# Video-editing environment replication kit

Reverse-engineered from a Claude Code cloud session (2026-12-05) so another Claude Code installation, e.g. on
Windows, can rebuild and verify the same video-editing environment on itself.

**To use it:** open Claude Code on the destination computer in an empty folder and paste everything after
`=== BEGIN PROMPT ===` in [`06_DESTINATION_CLAUDE_CODE_MASTER_PROMPT.md`](06_DESTINATION_CLAUDE_CODE_MASTER_PROMPT.md).

| # | Document | Contents |
|---|---|---|
| 1 | [01_SOURCE_ENVIRONMENT_AUDIT.md](01_SOURCE_ENVIRONMENT_AUDIT.md) | what exists, with versions and how each fact was verified |
| 2 | [02_VIDEO_EDITING_ARCHITECTURE.md](02_VIDEO_EDITING_ARCHITECTURE.md) | component diagram, interfaces, paths, env vars, render settings |
| 3 | [03_DEPENDENCY_AND_INSTALLATION_SPECIFICATION.md](03_DEPENDENCY_AND_INSTALLATION_SPECIFICATION.md) | every dependency: version, source, install, verify, problems |
| 4 | [04_VIDEO_EDITING_WORKFLOW.md](04_VIDEO_EDITING_WORKFLOW.md) | the five production pipelines step by step |
| 5 | [05_CROSS_PLATFORM_COMPATIBILITY.md](05_CROSS_PLATFORM_COMPATIBILITY.md) | Linux → Windows differences and adaptations |
| 6 | [06_DESTINATION_CLAUDE_CODE_MASTER_PROMPT.md](06_DESTINATION_CLAUDE_CODE_MASTER_PROMPT.md) | **the standalone prompt** (validation files embedded) |
| 7 | [07_REPLICATION_VALIDATION_CHECKLIST.md](07_REPLICATION_VALIDATION_CHECKLIST.md) | evidence-based pass/fail checklist |

`validation/` holds the tested Remotion project and four cross-platform Python scripts. `sample_output/` (not
committed: too large for git) holds the source's own validated render when it is present locally.
