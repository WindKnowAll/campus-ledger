# 交接记录

- 更新时间：2026-12-09 09:59
- 更新者（工具 + 模型）：Grok Bot（Charly）；复查与合并由同一助手按手册步骤完成（未使用 Claude Code / 码道 CLI）
- 分支和所基于的提交：`main`，基于 `2648db8`（标签 `m2`），工作区干净

## 1. 现在做到哪

- M1（add、list）和 M2（stats）都已完成并合并到 `main`，标签分别是 `m1`、`m2`。
- 复查时发现并已修复：`stats -m 2026-13` 这类非法月份原来不报错，只输出"没有记录"。修复在提交 `8f8a443`，新增了 `cli._parse_month()` 和六个测试用例。
- M3（export 和 README）还没开始。

## 2. 下一步（按顺序，写到能直接照做）

1. 开分支：`git switch -c feat/export`。
2. 做 3.1：新建 `ledger/exporter.py`，写 `write_csv(records, path)`，返回写出的条数。列和编码照 `docs/spec.md` 第 5 节。再在 `ledger/cli.py` 里加 `cmd_export()` 和 `export` 子命令。
   - 月份参数复用 `cli._parse_month()`；export 不给月份时导出全部，而 `_parse_month(None)` 会返回本月，所以只在给了月份时才调用它。
   - 取数据用 `store.list_all()`，按月筛选用 `stats.in_month()`。
3. 做 3.2：写 `README.md`，至少包括安装、四个命令的用法和示例、怎么跑测试。
4. 全部测试通过后合并到 `main`，打标签 `v1.0.0`。

## 3. 怎么验证

- `./.venv/bin/python -m pytest -q`（Linux）或 `./.venv/Scripts/python -m pytest -q`（Windows）。
- 3.1 做完后手动运行 `python -m ledger export out.csv -m 2026-12`，用 Excel 打开 `out.csv`，中文不能乱码。

## 4. 已定的决定（不要推翻，有异议先问）

- 金额以"分"为单位存成整数（`ledger/money.py`），不用浮点数。
- 用户输入有误时一律抛 `LedgerError`，由 `cli.main()` 统一打印"错误：…"并返回退出码 2。不要在别处 `sys.exit()`。
- `stats.py` 里只放纯函数，不访问数据库。取数据用 `store.list_all()`，再交给统计函数。
- 日期和月份的校验写法：先 `strptime` 解析，再要求格式化回去和原文完全一致（见 `cli._parse_date()`、`cli._parse_month()`）。这样 `2026-1-5`、`2026-13` 都会被拒绝。
- CSV 用带 BOM 的 UTF-8（Python 里是 `encoding="utf-8-sig"`），否则 Excel 打开中文会乱码。

## 5. 试过但不行的路

- `cli._parse_limit()` 最初用 `str.isdigit()` 判断条数是不是正整数：它会放过"²"这类字符，随后 `int()` 转换时程序直接崩溃。已改成先 `int()` 再捕获 `ValueError`。
- `cmd_stats()` 最初用 `args.month or 本月` 取月份，没有校验格式，非法月份被当成"没有记录"。凡是用户输入的日期、月份，都必须经过 `_parse_date()` 或 `_parse_month()`。

## 6. 已知问题

- `list` 没有分页，记录很多时只能靠 `-n` 控制条数。不在本期范围内。
- 没有修改和删除记录的命令，记错了只能直接改数据库。不在本期范围内。

## 7. 待确认的事

- 统计结果要不要显示各分类的占比？`docs/spec.md` 写的是本期不显示，如果想加需要先改需求。
