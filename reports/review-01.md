# 评审 01：部署变更触发 CI

- 手段：脚本回归，读取 PR 工作流的 YAML。
- 对象：原工作流的 pull_request 路径过滤；只改部署文件的 PR #11 没有检查记录。
- 判据：工作流对所有 PR 运行同名必需检查。\n- 结果：在 PR #14 的 `16fac99` 重现失败，GitHub 返回 blocked；`18d38d5` 恢复后通过。组员审阅并批准正式修复 [PR #13](https://github.com/Eppiehu/campusclaw-nexus-group-project/pull/13)。此记录依据当时保留的运行补写。
- 复跑：`make check`（`tests_nexus/test_quality_gate.py`）。失败/成功日志见 [gate.md](gate.md)。
