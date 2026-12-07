# 高风险核验：并发认领

- 手段：`make check` 在隔离 PostgreSQL 容器执行 `tests_nexus/test_lesson11_concurrency.py::test_two_schedulers_claim_submission_once`。
- 对象：同一份到期作答，两个独立 PostgreSQL 会话由 Barrier 同时释放，再执行 `claim_due_submissions()`。
- 判据：两连接 PID 不同；认领列表合计只包含一次该作答；最终状态为 `queued`。
- 结果：随完整门禁通过（47 项）。范围为数据库认领，Redis 投递、Worker 批改和进程崩溃恢复未在此用例中覆盖。[执行日志](https://github.com/Eppiehu/campusclaw-nexus-group-project/actions/runs/46647406211/job/142642205737)。
