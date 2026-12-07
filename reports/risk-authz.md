# 高风险核验：角色与班级权限

- 手段：`make check-security` 运行 `tests_nexus/test_business.py::test_class_and_binding_isolation` 和 `tests_nexus/test_external_mcp.py`。
- 对象：A 班教师修改 B 班应用或绑定 B 班模板，A 班学生获取应用列表，匿名/学生访问 MCP 管理入口。
- 判据：跨班资源返回 404；应用列表仅含 A 班；匿名返回 401，学生操作被拒绝。
- 结果：安全入口 7 项用例通过，依赖与密钥扫描未触发 HIGH 或 CRITICAL 门槛。[执行日志](https://github.com/Eppiehu/campusclaw-nexus-group-project/actions/runs/46647406399/job/142642206682)。
