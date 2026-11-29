# 第 11 课门禁核验

在 Linux 的干净 Git 检出目录安装 Git、GNU Make、Bash、tar 和 Docker Engine，并确认当前用户可以运行 Docker。首次需联网拉取镜像、依赖和扫描数据库。

```bash
make check-security
make check
```

安全入口检查班级和工具权限，并扫描依赖与密钥。完整入口运行后端测试、安全扫描和前端构建。每次创建独立的 PostgreSQL 与 Redis 容器，退出时回收。安全扫描发现 HIGH 或 CRITICAL 时返回非零。

## 部署文件曾跳过 CI

PR #11 仅改部署相关路径时未产生检查。PR #13 的回归用例读取工作流，要求 pull_request 不设置路径过滤。[回归测试提交](https://github.com/Eppiehu/campusclaw-nexus-group-project/commit/481d9cfcfd8ad0fe94b74906b61ed26b0f03b2b1) · [PR 检查记录](https://github.com/Eppiehu/campusclaw-nexus-group-project/pull/13/checks)。

主分支保护的初次查询返回 required_status_checks.contexts 为空。仓库管理员须在 main 的有效保护规则里要求 Nexus quality gate 成功。只有 GitHub 显示该必需检查阻止合并时，才可计为拦截证据。
