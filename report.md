# CampusClaw Nexus 项目报告

> 基于 Agentic RAG、MCP 与人机协同知识演进的智能教学平台 ｜ 第 11 课 展示与复盘 ｜ 王闯、陈思宇

| 项目 | 内容 |
|---|---|
| 项目名称 | CampusClaw Nexus——基于 Agentic RAG、MCP 与人机协同知识演进的智能教学平台（选题：在课程 CampusClaw 上扩展） |
| 成员与分工 | **王闯**（GitHub `Eppiehu`）：制定规约 + 开发系统 + 项目验收。规约 `openspec/changes/`、`docs/`、`AGENTS.md`；后端、部署与可配置 MCP `app/nexus/`、`deploy/`（[PR #5](https://github.com/Eppiehu/campusclaw-nexus-group-project/pull/5)、[#11](https://github.com/Eppiehu/campusclaw-nexus-group-project/pull/11)、[#12](https://github.com/Eppiehu/campusclaw-nexus-group-project/pull/12)）；质量门禁 `Makefile`、`scripts/quality-gate.sh`、`.github/workflows/` 与 `reports/`（[PR #13](https://github.com/Eppiehu/campusclaw-nexus-group-project/pull/13)）。<br>**陈思宇**（GitHub `hxflb`）：开发系统 + 项目验收。Vue 页面拆分与路由、讲义与作业交互 `web/src/`，端到端用例 `web/e2e/`（[PR #8](https://github.com/Eppiehu/campusclaw-nexus-group-project/pull/8)）；审核并批准 PR #2、#3、#5、#11、#12、#13。<br>两人组，三个角色兼任；分工以各自提交记录和 PR 审核记录为依据。 |
| 仓库地址 | https://github.com/Eppiehu/campusclaw-nexus-group-project |
| 演示视频 | [百度网盘下载](https://pan.baidu.com/s/14wu0t5Q8nL_YoxntXohgeQ?pwd=nw7x)（提取码 nw7x，时长约 2 分 56 秒） |
| 线上地址 | http://123.56.140.128:8088（虚构种子账号，登录页提供预置账号按钮） |
| Harness | Codex |
| 支撑记录 | `reports/`：评审 3 份、高风险三查 3 份、压测、门禁记录、七类核查清单 |

## 1 一句话介绍

**面向高校课程的任课教师和本班学生**：学生向 AI 提问时拿不到可核对的讲义出处，教师逐份批改和统计作业耗时费力。CampusClaw Nexus 按班级隔离讲义与作业，问答中的每条结论都标注讲义出处，资料不足时登记为知识缺口而不编造；作业按学生本人的题目由服务端批改，教师复核后定分。在课程“讲义—助手—作业”三条主路径之上，我们新增了三项可独立验收的业务：

| 新增业务 | 做法 | 验收用例 |
|---|---|---|
| **知识缺口回补** | 未命中讲义的问题登记为候选缺口，同班相似问题按语义归并；教师审核后补充材料，索引真正生效才标记“已补入” | `test_gap_refusal_merge_review_and_fill` 等 6 项（均在 `tests_nexus/test_business.py`） |
| **同纲不同卷** | 同一模板为每名学生生成独立题目，标准答案只保存在服务端；开始作答即冻结，某人发卷失败不影响其他人 | `test_unique_papers_no_answer_leak_and_freeze`、`test_one_paper_failure_does_not_rollback_others` |
| **学情周报** | 程序统计人数与比率等事实，AI 只写解读，教师审核后发布；样本不足时提示“本周记录不够”，不推断趋势 | `test_weekly_sparse_review_and_class_scope` |

## 2 AI 写了什么

按课程默认做法，全部代码、规约与文档均由 AI（Harness 为 **Codex**）生成，经另一位组员评审后合入。代码与规约之外，AI 还产出了以下内容：

| 产出 | 写了什么 | 位置 |
|---|---|---|
| 规则文件 | 仓库边界、先规约后实现、服务端班级鉴权、PASS / FAIL / NOT RUN 区分、PR 交付格式 | `AGENTS.md`、`.github/pull_request_template.md` |
| 测试用例 | 业务、跨班隔离、MCP、迁移、Agent 边界、门禁回归、并发认领，pytest 共 47 项 | `tests_nexus/` |
| 验证命令编排 | 一次性 PostgreSQL + Redis 容器 → pytest → Trivy 依赖与密钥扫描 → 前端构建；CI 调用同一脚本 | `Makefile`、`scripts/quality-gate.sh`、`.github/workflows/nexus.yml` |
| 评审、三查与压测 | 3 份评审、并发 / 事务 / 权限三查、门禁先红后绿记录；100 并发讲义列表压测脚本 | `reports/`、`scripts/lesson11_bench.py` |
| 部署与运行说明 | Linux / Windows 一键部署、配置项、服务器升级验证 | `README.md`、`docs/linux-deploy.md` |

对 AI 产出按七类逐一核查（清单见 `reports/review-checklist.md`），每类的手段与判据如下：

| 类别 | 核查问题 | 检查手段 | 判据 |
|---|---|---|---|
| 接口入口 | 非法参数、未登录、跨班访问 | 脚本：`test_business.py`、`test_external_mcp.py` | 按契约断言 400 / 401 / 404 |
| 业务逻辑 | 版本切换、缺口、批改、周报是否符合规约场景 | AI 自审对照 `openspec/…/specs/` + 场景用例 | 代表场景用例全绿 |
| 数据库 | 迁移与事务边界 | 脚本：`test_mcp_migration.py` + 故障注入 | 新库与旧版升级均通过；异常时保留原版本 |
| 公共函数 | 错误参数、引用与能力边界 | 脚本：`test_agent_boundaries.py` | 边界断言全绿（未设覆盖率阈值） |
| 错误处理 | 索引失败、MCP 连接失败 | 脚本：故障注入用例 | 保留可用版本；错误可读且不泄露密钥 |
| 安全 | 越权、依赖漏洞与密钥 | 脚本：`make check-security`（权限反例 + Trivy） | 反例全绿；HIGH / CRITICAL 为 0 |
| 性能 | 并发读的延迟与正确性 | 脚本：`scripts/lesson11_bench.py` | 100% 返回 200 且仅含本班数据；P95 ≤ 2 秒 |

## 3 审核记录

共 3 份审核记录，其中 1 份由脚本发现、2 份由 AI 自审，均在 `reports/` 下：

| # | 手段与对象 | 查了什么 | 判据 | 结果与记录 |
|---|---|---|---|---|
| 1 | **脚本**：回归用例 `test_quality_gate.py` 读取工作流 YAML | 只改部署文件的 PR #11 没有触发 CI 检查 | 所有 PR 都必须触发必需检查 `Nexus quality gate` | `481d9cf` 用例为红，`ff97d45` 去掉路径过滤后转绿，用例常驻 `make check`；`review-01.md` |
| 2 | **AI 自审**：Codex 对照知识与 Agent 规约审 `app/nexus/jobs.py` | 新讲义版本索引失败时的版本切换 | 失败后 `active_version_id` 仍指向 v1，v2 标为 `index_failed` | 代码核对 + `test_failed_index_preserves_active_version` 通过；`review-02.md` |
| 3 | **AI 自审**：Codex 对照 `configurable-mcp` 规约审 `app/nexus/external_mcp.py` | 停用外部 MCP 或更换凭据后的调用边界 | 旧绑定不可再用；失败响应不含测试密钥 | `test_disable_failure_and_config_rotation` 通过；`review-03.md` |

人工审核体现在合入环节：`main` 上 7 个已合并 PR 均有另一位组员的 Approve；自 PR 流程建立（PR #2，2026-10-28）起，没有直接推送到 `main` 的提交。

## 4 高风险三查

三类高风险问题均由脚本复现，判据写在用例断言中，可用 `make check` 复跑（权限一项也可用 `make check-security`）：

| 风险 | 场景与手段 | 判据 | 结果与记录 |
|---|---|---|---|
| **并发** | `test_lesson11_concurrency.py::test_two_schedulers_claim_submission_once`：两个独立 PostgreSQL 会话由 Barrier 同时释放，对同一份到期作答执行 `claim_due_submissions()` | 两连接 PID 不同；认领结果合计只含一次该作答；最终状态 `queued` | 通过（未覆盖 Worker 崩溃恢复）；`risk-concurrency.md` |
| **事务** | `test_business.py::test_failed_index_preserves_active_version`：对已生效 v1 的讲义上传 v2，并注入向量生成异常 | `active_version_id` 仍为 v1；v2 为 `index_failed` | 通过；`risk-transaction.md` |
| **权限** | `test_class_and_binding_isolation` 与 `test_external_mcp.py`：A 班教师改 B 班应用或绑定 B 班模板、A 班学生取应用列表、匿名与学生访问 MCP 管理 | 跨班 404；列表只含 A 班；匿名 401；学生被拒 | 7 项通过；`risk-authz.md` |

另做讲义列表 100 并发只读压测：100/100 成功，P95 **309.7 ms**，吞吐 303.5 请求/秒（`reports/bench.md`）。

## 5 门禁与演示

**验证命令**（Linux + Git + GNU Make + Docker，在仓库根目录执行）：

```bash
make check-security
make check
```

2026-12-03 在 WSL Ubuntu 22.04.5 + Docker 29.1.3 上实跑：`make check-security` **7 passed**，`make check` **47 passed**，Trivy 两个扫描目标的漏洞数均为 0，前端构建成功，两条命令退出码均为 0（输出摘录见 `reports/gate.md`）。

`make check` → CI 工作流 `.github/workflows/nexus.yml` 中的必需检查 `Nexus quality gate` → `main` 规则集（28339047）要求该检查通过 → 组员评审后方可合并。门禁实际挡住过一次：

| 提交 | 结果 | 证据 |
|---|---|---|
| `16fac99`（PR #14，故意恢复路径过滤） | `test_every_pull_request_receives_the_gate` 失败，PR 合并状态为 blocked | [run 46275792408](https://github.com/Eppiehu/campusclaw-nexus-group-project/actions/runs/46275792408) |
| `18d38d5`（恢复面向所有 PR 的触发） | 同一必需检查通过，PR 可合并 | [run 46276059800](https://github.com/Eppiehu/campusclaw-nexus-group-project/actions/runs/46276059800) |

**演示录屏内容**（下载地址见报告开头）：开场说明项目与录屏顺序 → 在 Linux 终端依次运行上述两条验证命令并展示结果 → 打开 GitHub 展示红、绿两次运行 → 登录线上系统：教师查看讲义版本与作业批改，A 班学生提问并得到带讲义出处的回答，B 班学生只能进入 B 班空间。

## 6 复盘

**代价最大的一次返工是服务器部署。** 服务器只有 2 GiB 内存，在容器内构建 Vue 前端时内存耗尽，构建被迫中止。我们改为在工作站按冻结的锁文件完成类型检查与打包，新增预构建模式 `Dockerfile.nexus.prebuilt`，把产物传到服务器后重新制作镜像，并重做迁移与部署验证，代价是一次中断的构建外加一轮额外的构建、传输和验证（过程见 `docs/server-upgrade-verification.md`）。**教训：**小内存主机不在服务器上构建前端；部署前先确认目标机的内存与磁盘余量，并让 CI 产出可直接部署的构建产物。
