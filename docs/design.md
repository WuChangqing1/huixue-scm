# 设计基线 BL-DES-2.0
同一仓库：web/ Web组，backend/ 后端组，mobile/ 移动组，tools/ 与 deploy/ 运维组。HTTP入口 app.py，JSON API /api/health、/api/questions、/api/grade、/api/report；移动页面 /mobile。题库重构将数据与服务分离；成绩报告由后端计算。制品从已标记提交构建；测试、生产模拟环境使用同一个 ZIP 和 SHA-256；生产指针切换前做 HTTP 冒烟测试。无真实数据库、鉴权和生产网络；正式上线需迁移、认证、HTTPS、权限审计等补充措施。
