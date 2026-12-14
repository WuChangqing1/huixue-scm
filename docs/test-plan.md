# 测试计划 TEST-PLAN-2.0

测试范围：课程示例的题库、评分、成绩报表、移动页面、制品完整性、晋级与回滚。使用 Python 标准库、虚拟数据、本机 HTTP。发布时 QA 对照实际命令输出、Git 标签及制品清单验收，禁止将预期结果填作实际结果。

| 用例 | 需求 | 操作/输入 | 预期结果 |
|---|---|---|---|
| TC-01 | REQ-001 | test_service；GET /api/questions | 两道题，不暴露 answer |
| TC-02 | REQ-001 | POST /api/grade，正确答案 4、200 | 100 分 |
| TC-03 | REQ-001 | POST /api/grade，数组 [] | HTTP 400 |
| TC-04 | REQ-002 | test_question_bank，查 ID 1、99 | 命中题库、未知 ID 返回 None |
| TC-05 | REQ-003 | test_reporting，成绩 80/90/70 | 人数3、平均80、最高90 |
| TC-06 | REQ-004 | smoke，GET /mobile | HTTP 200 |
| TC-07 | REQ-005 | build + verify，比较 ZIP 与标签 | SHA-256 和内容一致 |
| TC-08 | REQ-005 | 未测试 v2.0.0 时直接 deploy prod | 拒绝晋级 |
| TC-09 | REQ-005 | test 后 deploy prod | 相同 tag、commit、SHA-256 |
| TC-10 | REQ-005 | rollback v1.5.0 | 上一稳定版通过 HTTP 冒烟；本地模拟用时≤1800秒 |
| TC-11 | CR-001 | test_empty_report、test_real_zero | 无数据返回 null，真实零分返回0 |
| TC-12 | REQ-005 | backup、git clone bundle | 校验成功并恢复各标签 |

退出条件：相关版本单元测试与冒烟全部通过，发布清单可追溯；真实远端 PR/评审由实际操作者验证；本地回滚不能替代生产环境全链路验证。实际测试报告由测试终端截图、GitHub Actions、artifacts/*.json 和 .runtime/audit.jsonl 构成。
