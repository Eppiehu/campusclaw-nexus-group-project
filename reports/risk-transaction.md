# 高风险核验：讲义版本切换

- 手段：`make check` 中用 `tests_nexus/test_business.py::test_failed_index_preserves_active_version` 注入向量生成异常。
- 对象：活动版本 v1 的讲义上传 v2，触发索引任务。
- 判据：失败后 `active_version_id` 指向 v1，v2 标为 `index_failed`。
- 结果：通过。该用例验证失败时版本状态一致，范围不包含 PostgreSQL 灾备恢复。[执行日志](https://github.com/Eppiehu/campusclaw-nexus-group-project/actions/runs/46647406211/job/142642205737)。
