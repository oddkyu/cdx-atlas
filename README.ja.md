# CDX Atlas (`cdx-atlas` v2.0.0)

**日本語** | [English](README.md) | [한국어](README.ko.md) | [简体中文](README.zh-CN.md)

**外部送信 0 Byte — 自分の PC 上だけで AI コーディングのセッション消費トークンを約 60% 削減します。**  
コマンド 1 行で **Claude Code · Cursor · VS Code (GitHub Copilot) · OpenAI Codex CLI · Google Antigravity** の 5 つの開発環境を一括接続し、**1 ターン Repo GPS マップ**、**1 ターン `@impact` 生コード編集パック**、**分かち書きのない日本語を含む 9 言語・大型 JSON スライス**、**`ERROR` なしの遅延・メモリ急増 (`>= 2.5σ`) 検知**、**自動整理される 5-IDE 共有ローカルメモリ**を提供します。

```bash
# macOS / Linux (PEP-668 安全・推奨):
uv tool install cdx-atlas && cdx-atlas --install

# Windows / venv (pip):
pip install cdx-atlas && cdx-atlas --install
```

- **完全ローカル動作（クラウド送信 0 Byte）:** 事前コンパイル済みネイティブホイール（`.so` / `.pyd`、Python `3.10`–`3.13`）としてローカル完結で動作します。外部 LLM API キーやアカウント連携は一切不要です。
- **登録不要・7 日間フル機能無料トライアル先行オープン (`$0`):** インストール直後から 7 日間フル機能が自動開始され、8 日目以降はエラーを出さずに **Safe Pass-Through** へ安全移行するため開発が中断しません。
- **公式製品ページ:** https://cdxengine.com/atlas_en.html  
- **開発者ドキュメント & CLI リファレンス:** https://cdxengine.com/atlas_docs_en.html  
- **お知らせ & 移行ガイド:** https://cdxengine.com/updates_en.html#atlas-v2-story  
- **PyPI パッケージ:** https://pypi.org/project/cdx-atlas/

---

## 移行ガイド：CDX Code Booster (1.x) → CDX Atlas v2.0.0

従来の **CDX Code Booster (1.x、最終版 `v1.5.2`)** は単一ファイル AST スライスからリポジトリ全体ナビゲーション・影響範囲解析・クロス IDE メモリ基盤へ進化したため、次世代機能は独立後継パッケージ **`cdx-atlas` (v2.0+)** として提供されます。

- **IDE 設定の自動置換:** `cdx-atlas --install` を実行すると、Cursor・VS Code 内の旧 `cdx-code-booster` MCP 設定を自動整理し、`cdx-atlas` へ切り替えます。
- **既存メモリの無損失移行:** `cdx-code-booster --export-team-memory .cdx/team_memory.json` で書き出し、`cdx-atlas --import-team-memory .cdx/team_memory.json` でそのまま引き継げます。

---

## 12 コマ漫画で見る CDX Atlas v2.0.0 の新機能

### Part 1（1–4 コマ）：1 ターン Repo GPS・同名ファイル衝突警告・`@impact` 編集パック
![CDX Atlas v2.0 Comic Part 1](assets/cdx_atlas_v2_comic_part1_en.jpg)

### Part 2（5–8 コマ）：9 言語・大型 JSON スライス & `ERROR` なしの `>= 2.5σ` 異常検知
![CDX Atlas v2.0 Comic Part 2](assets/cdx_atlas_v2_comic_part2_en.jpg)

### Part 3（9–12 コマ）：自動マージ・失敗試行の隔離 & 1 行 5-IDE ローカル接続
![CDX Atlas v2.0 Comic Part 3](assets/cdx_atlas_v2_comic_part3_en.jpg)

---

## 3 つの超軽量ローカル MCP ツール（スキーマ合計 約 600 トークン）

| MCP ツール | 主な機能 | 社内ベンチマーク実績 |
| :--- | :--- | :--- |
| `cdx_smart_file_read` | **Repo GPS** フォルダ地図（PageRank ハブ + `[SHADOW HAZARD]` 同名ファイル衝突警告）、**1 ターン `@impact:Symbol`** 行番号なし生コード編集パック（定義・呼び出し元・テスト）、AST・コールグラフ抽出、**日本語（分かち書きなし文書対応）含む 9 言語 (`NFKC`/CJK) & 大型 JSON スキーマ**精密スライス | 単体 **約 70%–98%** 削減・探索ターン **-63.2%** |
| `cdx_slim_log` | CI・ビルドの重複ノイズを除去し、自プロジェクトの `file:line` 障害フレームを先頭固定。`ERROR` 文字列が出ないレイテンシ・メモリ急増 (`>= 2.5σ`) も自動保全 | ログ **約 70%–99%** 削減（1,000 行 `INFO` 急増で `22,569 -> 78` トークン） |
| `cdx_agent_memory` | 5 つの IDE 間で共有するローカル SQLite WAL メモリ。旧版 (`v1 -> v2`) を自動統合し、ロールバック済み試行 (`[reverted]`) を `obsolete` 隔離して Top-9 要約（約 230 トークン）を出力 | メモ **約 91%** 圧縮・IDE 切替時の再説明ゼロ |

---

## クイックスタート例

- [`examples/01_quickstart_install.sh`](examples/01_quickstart_install.sh) — OS 別 1 行インストール・個別 IDE ターゲット指定・カスタム `--data-dir` 設定
- [`examples/02_verify_local_savings.py`](examples/02_verify_local_savings.py) — ご自身のリポジトリで Repo GPS・`@impact`・トークン削減率を 5 秒で実測するスクリプト
- [`examples/03_memory_relay_workflow.md`](examples/03_memory_relay_workflow.md) — Claude Code ↔ Cursor ↔ VS Code ↔ Codex ↔ Antigravity 間の引き継ぎプロンプト集

---

## リポジトリ範囲・セキュリティ・ライセンス

本公開リポジトリは公式 `cdx-atlas` PyPI パッケージのドキュメント・ビジュアルガイド・ローカル連携例を掲載しています。ネイティブコアエンジンは PyPI (`https://pypi.org/project/cdx-atlas/`) の事前コンパイル済みプラットフォーム別ホイールとして配布されます。

- ローカルプライバシー方針（外部送信 0 Byte）：[`SECURITY.md`](SECURITY.md)
- ライセンス・利用規約：[`LICENSE`](LICENSE) / [`EULA.md`](EULA.md)
- お問い合わせ：`support@cdxengine.com`
