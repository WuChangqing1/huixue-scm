# 慧学课程与考试服务平台
软件配置管理课程实验的最小可运行项目，全部使用虚拟数据，不代表真实高校系统。
Python 3.10+，仅标准库。运行 `python -m unittest discover -s tests -v`，启动 `python app.py --port 8000` 后访问 http://127.0.0.1:8000 。
配置项见 docs/cm-plan.md，需求与设计见 docs/requirements.md、docs/design.md；版本制品由 tools/release.py 从 Git 标签构建，工具帮助见 `python tools/release.py -h`。
