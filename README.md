# campus-ledger（校园记账本）

一个命令行记账工具：记一笔开销、看最近的记录、按月按分类统计、导出 CSV。
只用 Python 标准库和 SQLite，没有第三方运行时依赖。

本仓库按《Coding Agent 的项目交接与模型切换》实验手册步骤建立。代码实现参考了随手册发放的参考实现，开发与文档由 Grok Bot（Charly）协助完成；未使用 Claude Code / CC Switch / DeepSeek / 华为云码道 CLI 做现场联调。

## 安装

需要 Python 3.10 或更高版本。

Windows（PowerShell）：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
```

macOS / Linux：

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

`requirements-dev.txt` 里只有 pytest，是跑测试用的。只想使用程序的话，建好虚拟环境即可。

## 使用

```text
python -m ledger add 12.5 午饭 -c 餐饮 -d 2026-12-01
python -m ledger add 45 教材 -c 学习
python -m ledger list
python -m ledger stats -m 2026-12
python -m ledger export 十二月.csv -m 2026-12
```

| 命令 | 作用 | 参数 |
| --- | --- | --- |
| `add <金额> <说明>` | 记一笔 | `-c 分类`（默认"其他"），`-d 日期`（`YYYY-MM-DD`，默认今天） |
| `list` | 看最近的记录，新的在前 | `-n 条数`（默认 10） |
| `stats` | 某个月的总额和各分类金额 | `-m 月份`（`YYYY-MM`，默认本月） |
| `export <文件路径>` | 导出 CSV | `-m 月份`（不填则导出全部） |

说明：

- 金额必须大于 0，最多两位小数。
- 数据存在当前目录下的 `ledger.db` 里。想换位置，用 `python -m ledger --db 路径 <命令>`，或者设置环境变量 `LEDGER_DB`。
- 导出的 CSV 是带 BOM 的 UTF-8 编码，用 Excel 直接打开中文不会乱码。
- 输入有误时，程序输出一行以"错误："开头的说明，退出码为 2。

## 运行测试

```text
python -m pytest -q
```

## 目录

```text
ledger/
  cli.py        命令行参数解析、输入校验、打印
  store.py      数据库读写
  money.py      金额在"元"和"分"之间转换
  stats.py      统计计算（纯函数）
  exporter.py   导出 CSV
  errors.py     LedgerError
tests/          与模块同名的测试
docs/
  spec.md       需求规格
  plan.md       开发计划
  HANDOFF.md    交接记录
AGENTS.md       给 coding agent 看的项目规矩
CLAUDE.md       只有一行，把兼容 Claude Code 的工具指向 AGENTS.md（本实验实际使用 Grok）
```
