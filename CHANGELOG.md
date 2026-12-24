# Changelog

Versions follow semantic versioning. Dates and release links are added only after a real release.

## Unreleased — 1.0.0 candidate

- Package 13 Codex skills, user guidance, SDD templates and project-local records together.
- Preserve the original 61 workflow checks and add isolated installer regression tests.
- Report source and managed versions with `skills/setup.py version`. Migrate recognized unversioned installations via `upgrade`.
- Run registry validation inside the installation transaction. Keep upgrade backups outside the discovery directory.
- Add an offline demo, six scenarios, 22 reusable prompts, Chinese and English introductions, and macOS/Linux CI configuration.

### Before upgrading

Use the same user and Codex home. Keep a copy of local customizations. The installer will stop if managed files have drifted. Review [migration instructions](docs/installation.md).

### Outstanding validation

Hosted CI, independent behavioral and risk reviews and a remote release checkout require separate evidence. No license is included.
