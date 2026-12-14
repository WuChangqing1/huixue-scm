# 需求追踪矩阵（计划映射，实际提交号以 git log 和 Release manifest 为准）
| 需求/变更 | 分支 | 配置项 | 验证 | 目标标签 |
|---|---|---|---|---|
| REQ-001 | main | app.py, backend/service.py | test_service, smoke | v1.5.0 |
| REQ-002 | feature/backend-REQ-002 | backend/ | test_question_bank | v2.0.0 |
| REQ-003 | feature/web-REQ-003 | web/, backend/reporting.py | test_reporting, smoke | v2.0.0 |
| REQ-004 | feature/mobile-REQ-004 | mobile/ | smoke | v2.0.0 |
| REQ-005 | feature/ops-REQ-005 | tools/, deploy/, docs/security.md | release.py, smoke | v2.0.0 |
| CR-001 | hotfix/CR-001-empty-report | backend/reporting.py, docs/changes/CR-001.md | test_empty_report | v2.0.1 |
