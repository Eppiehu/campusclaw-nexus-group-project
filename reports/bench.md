# 性能核验：讲义列表

- 手段：Linux CI 创建隔离 PostgreSQL/Redis、初始化两班虚构讲义并启动单 worker Gunicorn。用 `python scripts/lesson11_bench.py` 对固定回环地址 `127.0.0.1:8089` 发起一次同时释放的 100 请求批次。
- 对象：同一个 A 班学生的 `GET /api/nexus/materials`。登录热身计时排除在外。吞吐按成功请求数除以该批次总时间。
- 判据：100 个请求均返回 200 且数据限于 A 班，P95 ≤ 2 秒。失败则验收 job 返回非零。
- 实测：100/100 通过，P95 309.7 ms，303.5 请求/秒。[日志及运行环境](https://github.com/Eppiehu/campusclaw-nexus-group-project/actions/runs/46648789537/job/142647034916)。夹具较小，未覆盖公网、SSE 或大知识库。
- 复跑：见 [工作流](../.github/workflows/lesson11-evidence.yml) 的 `recording` job，依次启动该文件声明的服务、安装依赖、初始化资料、运行 Gunicorn（仅回环端口），再执行 `python scripts/lesson11_bench.py`。仅在独立测试库运行。
