# AI Project Markdown Template
跨平台 AI 代理人共用專案知識、工作規範與交接框架。開發中；平台實機驗收尚未完成。

The installable payload is `template/`; `docs/` contains framework development history and is not installed. See [migration](docs/MIGRATION.md), [architecture](docs/ARCHITECTURE.md), [backlog](docs/BACKLOG.md). Native entries route to `.ai/CORE.md`. Web agents explicitly identify repository and read `.ai/platforms/<platform>.md`. Use `.ai/PROMPTS.md` for short commands. Existing repositories must compare and reconcile collisions; never overwrite existing instructions or memory. Installer and automated validation are in development. No license is inferred.
