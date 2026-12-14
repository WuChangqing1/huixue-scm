# 慧学项目配置管理计划 CM-PLAN-2.0
## 范围、角色、职责
四开发组共用单仓库，六周交付；CM管理员维护基线、标签和制品；CCB负责人组织变更审查、批准；开发组负责人负责各自分支及同行评审；QA负责独立验收；运维负责备份、发布、回滚。人员以实际课程分工/远端账号登记，角色不可作为虚构成员证据。
## 配置资源
Git/GitHub、Python 3.10+、Windows/PowerShell、浏览器；本地测试/生产模拟环境；远端仓库与独立备份目录（正式项目异机/加密备份）。
## 六周计划
W1 需求与现状基线；W2 设计基线；W3–4 四组开发；W5 集成测试/代码基线；W6 发布及回滚演练；紧急变更走 hotfix 并回合 develop。实验允许同日压缩模拟各阶段，实际操作时间以 Git 为准。
## 配置项
| ID | 配置项 | 路径 | 周次 |
|---|---|---|---|
| CI-01 | 配置管理计划 | docs/cm-plan.md | W1 |
| CI-02 | 需求 | docs/requirements.md | W1 |
| CI-03 | 设计 | docs/design.md | W2 |
| CI-04 | 后端代码 | backend/, app.py | W5 |
| CI-05 | Web代码 | web/ | W5 |
| CI-06 | 移动端 | mobile/ | W5 |
| CI-07 | 测试代码 | docs/test-plan.md, tests/, tools/smoke.py | W5 |
| CI-08 | 构建/部署 | tools/release.py, deploy/ | W5 |
| CI-09 | 安全材料 | docs/security.md | W6 |
| CI-10 | 追踪及变更 | docs/traceability.md, docs/changes/ | W6/变更时 |
| CI-11 | 发布制品 | artifacts/ ZIP + JSON (外部归档) | W6 |
| CI-12 | 运行及备份证据 | .runtime/, git bundle (外部归档) | W6 |
## 基线
v1.5.0 原有稳定版；BL-REQ-2.0 需求；BL-DES-2.0 设计；BL-CODE-2.0 集成；v2.0.0 发布；v2.0.1 紧急修复。标注标签不可移动，受控变更须建立新提交和新标签；需求和设计可在实验初始化时共用快照（逻辑不同）。代码基线与发布标签可指向同内容的不同提交，需确认 tree 一致；发布基线只在验收后认可。
## 版本/权限/变更
Git Flow：main 稳定发布，develop 集成，feature/<组>-REQ-xxx，release/x.y.z，hotfix/CR-xxx-描述；提交 type(scope): REQ/CR-xxx summary；发布 vMAJOR.MINOR.PATCH；BL-类型-版本 为文档/代码基线。main/develop 保护，禁止直接推送、强推与删除，PR+测试+至少一名非作者评审；个人仓库 owner/collaborator 仅有两级权限，实际项目使用组织角色分级。变更申请→CCB影响分析/决定→独立分支→测试→PR评审→合并→发布/关闭；PR/Issue 记录身份时间，真实记录才算审批。
## 构建发布与备份
git archive 从发布标签生成 ZIP，manifest 记 commit/SHA-256/REQ/CR；测试环境通过 HTTP 冒烟后将同一文件晋级生产模拟环境；回滚验证上一稳定版并原子切换本地目录指针，记录用时。每日工作结束 CM 推送、每周 CM bundle + 制品 + 日志异地备份，每次基线/发布前后备份，QA 每周恢复验证。恢复用 git clone <bundle>；保留发布版本至少整个项目周期，生产策略另行审批。
