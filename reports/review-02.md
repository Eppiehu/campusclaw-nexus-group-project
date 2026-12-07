# 评审 02：索引失败后保留可用讲义

- 手段：Codex 自审，对照知识和 Agent 规约检查事务边界，复核故障注入用例的输出。
- 对象：`app/nexus/jobs.py` 的索引生成及版本切换，`tests_nexus/test_business.py::test_failed_index_preserves_active_version`。
- 判据：新版向量生成抛出异常后，活动版本 ID 保持旧值，新版状态为 `index_failed`。
- 结果：代码核对与测试均通过。本次为复查，测试保存在仓库，覆盖索引异常场景。
- 复跑：`make check`。参见 [运行日志](https://github.com/Eppiehu/campusclaw-nexus-group-project/actions/runs/46647406211/job/142642205737) 和 [事务核验](risk-transaction.md)。
