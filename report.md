# CampusClaw Nexus 项目报告

- 仓库：[Eppiehu/campusclaw-nexus-group-project](https://github.com/Eppiehu/campusclaw-nexus-group-project)
- 演示视频下载：网盘分享链接待补。课堂派上传时应使用与仓库一致的最终版。
- 分工：**Eppiehu** 负责实现基线导入、部署、可配置 MCP 与质量门禁（[PR #5](https://github.com/Eppiehu/campusclaw-nexus-group-project/pull/5)、[#11](https://github.com/Eppiehu/campusclaw-nexus-group-project/pull/11)、[#12](https://github.com/Eppiehu/campusclaw-nexus-group-project/pull/12)、[#13](https://github.com/Eppiehu/campusclaw-nexus-group-project/pull/13)）。**hxflb** 负责 Vue 页面拆分、前端路由及讲义和作业交互（[PR #8](https://github.com/Eppiehu/campusclaw-nexus-group-project/pull/8)），并审核门禁变更（[PR #13](https://github.com/Eppiehu/campusclaw-nexus-group-project/pull/13)）。

## 1. 一句话介绍

CampusClaw Nexus 面向教师和学生，帮助教师管理班级讲义和作业，让学生查阅本班资料并核对问答依据。项目入口和角色说明见 [README.md](README.md)。

## 2. AI 写了什么

代码与规约采用 AI 生成、组员评审的课程流程，使用 **Codex** 作为 Harness。额外产出包括协作与安全规则 [AGENTS.md](AGENTS.md)，程序可执行的业务和接口用例 [tests_nexus/](tests_nexus/)，运行与验收说明 [README.md](README.md) / [docs/linux-deploy.md](docs/linux-deploy.md)，检查编排 [Makefile](Makefile) / [scripts/quality-gate.sh](scripts/quality-gate.sh)，以及下节的三份审核记录。[七类核查清单](reports/review-checklist.md) 列了手段、判据和当前覆盖边界。

## 3. 审核记录

[部署触发回归](reports/review-01.md) 由脚本发现路径过滤缺口，[讲义版本事务](reports/review-02.md) 和 [MCP 停用](reports/review-03.md) 由 Codex 对照规约与测试复查。正式门禁变更由 hxflb 批准后合入，审批及修复记录见 [PR #13](https://github.com/Eppiehu/campusclaw-nexus-group-project/pull/13)。

## 4. 高风险三查

[并发](reports/risk-concurrency.md) 用两个 PostgreSQL 会话验证同一作答只被认领一次；[事务](reports/risk-transaction.md) 注入索引异常，断言旧版本仍生效；[权限](reports/risk-authz.md) 检查跨班编辑、绑定及 MCP 管理拒绝。三条记录均给出用例位置和实测结果。另在隔离环境对讲义列表执行 100 并发只读请求，P95 309.7 ms，全部返回本班资料，见 [reports/bench.md](reports/bench.md)。

## 5. 门禁与演示

在安装 Docker Engine、Git 和 GNU Make 的 Linux 环境，从仓库根目录执行。完整门禁运行 47 项后端测试、Trivy 扫描及前端构建，安全入口单独通过 7 项测试及扫描。录屏摘录 Linux 执行日志，随后在隔离环境用 A 班学生账号打开讲义正文。

```bash
make check-security
make check
````

`main` 要求 CI 的 `Nexus quality gate` 成功。验证 PR #14 用真实回归复现红灯，GitHub 合并状态为 blocked，恢复正确配置后同一检查通过。日志与核对命令见 [reports/gate.md](reports/gate.md)。

## 6. 复盘

服务器只有 2 GiB 内存，首次在容器里构建 Vue 前端时出现内存压力。我们中止构建，在工作站重跑类型检查和打包，传输前端产物到服务器，用预构建模式重新制作镜像并做部署验证。代价是一次中断的构建和一轮额外的产物构建、传输和验证。过程见 [docs/server-upgrade-verification.md](docs/server-upgrade-verification.md)。
