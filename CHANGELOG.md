# Changelog

## [0.1.0] - 2026-12-27

Initial public release, published 2026-12-27.

Repository created: 2026-08-02. First commit committer date: 2026-07-15, which predates repository creation and is labelled here for honesty, not as the release date.

### Added

- AST visitor flagging os, subprocess, and sys imports
- Direct eval and exec call detection, plus banned attribute calls such as os.system
- Syntax errors returned as violations
- Six unit tests and professional README and community files
