# 七类核查清单

以 Linux 仓库根目录的 `make check` 和 `make check-security` 为入口。实际运行见 [完整门禁](https://github.com/Eppiehu/campusclaw-nexus-group-project/actions/runs/46647406211/job/142642205737) 与 [安全检查](https://github.com/Eppiehu/campusclaw-nexus-group-project/actions/runs/46647406399/job/142642206682)。

| 核查 | 核查问题与手段 | 判据及当前范围 |
|---|---|---|
| 接口入口 | `tests_nexus/test_business.py`、`tests_nexus/test_external_mcp.py`：提交非法参数、匿名访问及跨班访问 | 400、401、404，按各接口实际契约断言 |
| 业务逻辑 | Codex 对照 `openspec/changes/group-project-baseline/specs/` 与 `tests_nexus/test_business.py` | 版本更新、知识缺口、批改与周报代表场景通过。规约全量覆盖率未统计 |
| 数据库 | `tests_nexus/test_mcp_migration.py` 和 [事务核验](risk-transaction.md) | 新库与旧版升级通过，异常保留原版本。生产规模查询计划未验收 |
| 公共函数 | `tests_nexus/test_agent_boundaries.py` 与业务测试 | 对错误参数、引用和能力边界设断言。当前未设置覆盖率硬阈值 |
| 错误处理 | `tests_nexus/test_business.py` 索引失败、`tests_nexus/test_external_mcp.py` 连接失败 | 保留可用版本，错误可读且不暴露密钥 |
| 安全 | `make check-security`，调用权限反例与 Trivy 依赖/密钥扫描 | 反例均通过，扫描无 HIGH/CRITICAL 失败项 |
| 性能 | [讲义列表压测](bench.md)，100 个同步请求 | 100% 通过且 P95 ≤ 2 秒。实测 309.7 ms，SSE 未测，完整门禁不含此单独任务 |
