# CDX Atlas (`cdx-atlas` v2.0.0)

**简体中文** | [English](README.md) | [한국어](README.ko.md) | [日本語](README.ja.md)

**零字节外传 — 100% 本地运行，为 AI 编程会话节省约 60% 的 Token 配额。**  
一条命令即可接入 **Claude Code · Cursor · VS Code (GitHub Copilot) · OpenAI Codex CLI · Google Antigravity** 五大开发环境，提供 **1 轮 Repo GPS 项目架构地图**、**1 轮 `@impact` 纯净源码编辑包**、**含中文/日文/韩文在内的 9 种语言与大型 JSON 精准切片**、**无 `ERROR` 延迟/内存飙升 (`>= 2.5σ`) 自动捕获**，以及**自动整理的 5-IDE 本地共享记忆**。

```bash
# macOS / Linux (PEP-668 安全，推荐):
uv tool install cdx-atlas && cdx-atlas --install

# Windows / 虚拟环境 (pip):
pip install cdx-atlas && cdx-atlas --install
```

- **100% 本地执行（外传 0 Byte）：** 基于预编译原生二进制 Wheel（`.so` / `.pyd`，支持 Python `3.10`–`3.13`），完全在本地机器运行，无需任何外部 LLM API Key 或云端账号。
- **免注册 7 天全功能免费试用先行开放 (`$0`)：** 安装后自动开启 7 天全功能体验；第 8 天起平滑切入 **Safe Pass-Through** 透传模式，绝不中断日常编码。
- **官方产品页：** https://cdxengine.com/atlas_en.html  
- **开发者文档与 CLI 手册：** https://cdxengine.com/atlas_docs_en.html  
- **更新公告与迁移指南：** https://cdxengine.com/updates_en.html#atlas-v2-story  
- **PyPI 官方包：** https://pypi.org/project/cdx-atlas/

---

## 升级迁移说明：CDX Code Booster (1.x) → CDX Atlas v2.0.0

随着 **CDX Code Booster (1.x，最终版 `v1.5.2`)** 从单文件 AST 切片升级为完整的仓库导航、影响面分析与跨 IDE 共享记忆引擎，所有新特性均由独立继任包 **`cdx-atlas` (v2.0+)** 持续迭代。

- **IDE 配置自动替换：** 运行 `cdx-atlas --install` 将自动清理 Cursor 与 VS Code 中的旧版 `cdx-code-booster` MCP 条目并注册 `cdx-atlas`。
- **已有记忆无损迁移：** 先执行 `cdx-code-booster --export-team-memory .cdx/team_memory.json` 导出，再执行 `cdx-atlas --import-team-memory .cdx/team_memory.json` 即可完整导入。

---

## 12 格漫画快速看懂 CDX Atlas v2.0.0 新功能

### Part 1（第 1–4 格）：1 轮 Repo GPS 地图 · 重名文件冲突告警 · `@impact` 编辑包
![CDX Atlas v2.0 Comic Part 1](assets/cdx_atlas_v2_comic_part1_en.jpg)

### Part 2（第 5–8 格）：9 语言与大型 JSON 切片 & 无 `ERROR` 的 `>= 2.5σ` 异常捕获
![CDX Atlas v2.0 Comic Part 2](assets/cdx_atlas_v2_comic_part2_en.jpg)

### Part 3（第 9–12 格）：旧版自动合并 · 死胡同隔离 & 一行接入 5 大 IDE
![CDX Atlas v2.0 Comic Part 3](assets/cdx_atlas_v2_comic_part3_en.jpg)

---

## 3 个超轻量本地 MCP 工具（Schema 总计约 600 Tokens）

| MCP 工具 | 核心能力 | 内部基准测试表现 |
| :--- | :--- | :--- |
| `cdx_smart_file_read` | **Repo GPS** 目录架构图（PageRank 核心枢纽 + `[SHADOW HAZARD]` 重名文件冲突警告）、**1 轮 `@impact:Symbol`** 无行号前缀纯净编辑包（定义 + 跨文件调用点 + 测试）、AST/调用图切片，以及**含中文/日文/韩文在内的 9 语种 (`NFKC`/CJK) 与大型 JSON Schema** 精准切片 | 单次载荷减少 **约 70%–98%** · 探索轮次 **-63.2%** |
| `cdx_slim_log` | 剔除 CI/构建重复噪声，将项目自身 `file:line` 故障帧置顶；即便日志中完全没有 `ERROR` 字样，也能自动保留偏离基线 `>= 2.5σ` 的延迟或内存飙升行 | 日志压缩 **约 70%–99%**（1,000 行 `INFO` 抖动 `22,569 -> 78` Tokens） |
| `cdx_agent_memory` | 跨 5 大 IDE 共享的本地 SQLite WAL 记忆库 — 自动合并旧版草稿 (`v1 -> v2`)、隔离已回滚的无效尝试 (`[reverted]` → `obsolete`)，并输出紧凑 Top-9 摘要（约 230 Tokens） | 记忆压缩 **约 91%** · 切换 IDE 无需重新解释上下文 |

---

## 快速上手示例

- [`examples/01_quickstart_install.sh`](examples/01_quickstart_install.sh) — 各系统一行安装、指定单个 IDE 目标及自定义 `--data-dir` 存储路径
- [`examples/02_verify_local_savings.py`](examples/02_verify_local_savings.py) — 5 秒内在你自己的代码仓库实测 Repo GPS、`@impact` 与 Token 节省率
- [`examples/03_memory_relay_workflow.md`](examples/03_memory_relay_workflow.md) — Claude Code ↔ Cursor ↔ VS Code ↔ Codex ↔ Antigravity 接力工作流提示词模板

---

## 仓库范围、安全与许可

本公开仓库用于托管官方 `cdx-atlas` PyPI 包的文档、架构漫画指南及本地集成示例。核心原生引擎仅通过 PyPI (`https://pypi.org/project/cdx-atlas/`) 以预编译平台二进制 Wheel 形式分发。

- 零字节本地隐私政策：[`SECURITY.md`](SECURITY.md)
- 许可与最终用户协议：[`LICENSE`](LICENSE) / [`EULA.md`](EULA.md)
- 联系支持：`support@cdxengine.com`
