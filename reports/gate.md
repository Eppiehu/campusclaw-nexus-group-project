# 第 11 课门禁核验

在 Linux 的干净 Git 检出目录安装 Git、GNU Make、Bash、tar 和 Docker Engine，并确认当前用户可以运行 Docker。首次需联网拉取镜像、依赖和扫描数据库。

```bash
make check-security
make check
```

安全入口检查班级和工具权限，并扫描依赖与密钥。完整入口运行后端测试、安全扫描和前端构建。每次创建独立的 PostgreSQL 与 Redis 容器，退出时回收。安全扫描发现 HIGH 或 CRITICAL 时返回非零。

## 部署文件曾跳过 CI

PR #11 仅改部署相关路径时未产生检查。PR #13 的回归用例读取工作流，要求 pull_request 不设置路径过滤。[回归测试提交](https://github.com/Eppiehu/campusclaw-nexus-group-project/commit/481d9cfcfd8ad0fe94b74906b61ed26b0f03b2b1) · [PR 检查记录](https://github.com/Eppiehu/campusclaw-nexus-group-project/pull/13/checks)。

## 第一次回归测试

| 提交 | 手段和判据 | GitHub Actions 结果 |
|---|---|---|
| `481d9cf` | 回归用例检查所有 PR 都能收到状态检查。原工作流设置了路径过滤，部署变更可能被跳过。 | [后端失败](https://github.com/Eppiehu/campusclaw-nexus-group-project/actions/runs/46273834925/job/141380477432)，同轮前端通过。 |
| `ff97d45` | 移除 PR 路径过滤，调用与验收机相同的 `make check`，任一阶段返回非零即失败。 | [Linux 完整检查通过](https://github.com/Eppiehu/campusclaw-nexus-group-project/actions/runs/46273959704/job/141380875720)。 |

## main 强制门禁实测

2026-11-29，仓库管理员启用了[规则集 28339047](https://github.com/Eppiehu/campusclaw-nexus-group-project/rules/28339047)。回读 main 生效规则，GitHub Actions（应用 ID 15368）的 Nexus quality gate 为必需检查。可用下列只读命令核对当前设置。

```bash
gh api repos/Eppiehu/campusclaw-nexus-group-project/rules/branches/main --jq '.[] | select(.type=="required_status_checks") | .parameters.required_status_checks'
```

[验证 PR #14](https://github.com/Eppiehu/campusclaw-nexus-group-project/pull/14) 以 main 为目标，复现与修复均在独立分支。

| 提交 | 观察结果 | 证据 |
|---|---|---|
| 16fac99 | 恢复路径过滤后，test_every_pull_request_receives_the_gate 失败，其余 45 项通过。此时 gh pr checks 14 --required 返回 Nexus quality gate fail，退出码 1，GitHub API 返回 mergeable_state=blocked。 | [失败日志](https://github.com/Eppiehu/campusclaw-nexus-group-project/actions/runs/46275792408/job/141386651164) |
| 18d38d5 | 恢复面向所有 PR 的触发条件，同一必需检查通过。组员评审是独立的合并条件。 | [通过日志](https://github.com/Eppiehu/campusclaw-nexus-group-project/actions/runs/46276059800/job/141387456078) |

复核历史结果可运行以下命令。第一条应返回非零，第二条应返回零。

```bash
gh run view 46275792408 -R Eppiehu/campusclaw-nexus-group-project --exit-status
gh run view 46276059800 -R Eppiehu/campusclaw-nexus-group-project --exit-status
```

## 本地 Linux 复跑（2026-12-03）

环境：WSL2 Ubuntu 22.04.5 LTS，Docker 29.1.3，GNU Make 4.3；检出 `19256c4`。两条命令依次执行，输出用 `tee` 保存后摘录关键行，全过程见演示录屏。

```text
$ make check-security 2>&1 | tee ~/check-security.log      # 退出码 0
$ make check 2>&1 | tee ~/check.log                        # 退出码 0
$ grep -E '[0-9]+ passed' ~/check-security.log ~/check.log
/home/spark/check-security.log:7 passed, 5 warnings in 3.39s
/home/spark/check.log:47 passed, 8 warnings in 32.17s
$ grep -A9 'Report Summary' ~/check.log                    # Trivy
requirements.txt    pip   Vulnerabilities 0
web/pnpm-lock.yaml  pnpm  Vulnerabilities 0
$ grep -E 'built in' ~/check.log
✓ built in 5.52s
```
