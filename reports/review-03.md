# 评审 03：停止外部 MCP 连接后的调用边界

- 手段：Codex 自审，对照 [可配置 MCP 规约](../openspec/changes/configurable-mcp/specs/mcp-connections/spec.md) 核对运行时鉴权，并查本地协议回归。
- 对象：`app/nexus/external_mcp.py`，`tests_nexus/test_external_mcp.py::test_disable_failure_and_config_rotation`。
- 判据：连接停用或凭据变更时，旧绑定不能继续使用；失败响应不泄漏测试密钥。
- 结果：代码核对与测试通过，协议测试在回环地址运行。[MCP 实现评审 PR #12](https://github.com/Eppiehu/campusclaw-nexus-group-project/pull/12)。
- 复跑：`make check-security`。[安全检查日志](https://github.com/Eppiehu/campusclaw-nexus-group-project/actions/runs/46647406399/job/142642206682)。
