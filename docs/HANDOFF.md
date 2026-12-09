# 交接记录

- 更新时间：2026-12-09 09:57
- 更新者（工具 + 模型）：未实测（本机未安装 Claude Code / CC Switch，无 API Key）；本步由本地按实验手册模拟主模型 A 交接
- 分支和所基于的提交：`feat/stats`，基于 `b2a372b`（工作区里有未提交的改动，随本次 wip 提交一起入库）

## 1. 现在做到哪

- M1（add、list）已完成，合并到 `main`，标签 `m1`。
- M2 的 2.1 `sum_by_month()` 已完成并提交。
- M2 的 2.2 做了一半：`ledger/stats.py` 里的 `sum_by_category()` 已写好，四个测试里三个通过，一个失败。
- 2.3 `stats` 命令还没开始，`ledger/cli.py` 里没有任何 stats 相关的代码。

## 2. 下一步（按顺序，写到能直接照做）

1. 修复失败的测试 `tests/test_stats.py::test_sum_by_category_empty_month`。
   原因：`sum_by_category()` 最后的 `if totals:` 在没有记录时不进入分支，函数返回了 `None`。按 `docs/spec.md` 和计划 2.2，空月份应返回空字典 `{}`。
2. 跑全部测试，全部通过后把 `docs/plan.md` 的 2.2 勾掉，提交。
3. 做 2.3：在 `ledger/cli.py` 里加 `cmd_stats()` 和 `stats` 子命令，输出格式照 `docs/spec.md` 第 4 节。写法参照同文件里的 `cmd_list()`。先在 `tests/test_cli.py` 里写测试。

## 3. 怎么验证

- `./.venv/bin/python -m pytest -q`：见本次实测结果（有失败）。
- 2.3 做完后手动运行：`./.venv/bin/python -m ledger stats -m 2026-12`

## 4. 已定的决定（不要推翻，有异议先问）

- 金额以"分"为单位存成整数（`ledger/money.py`），不用浮点数。
- 用户输入有误时一律抛 `LedgerError`，由 `cli.main()` 统一打印"错误：…"并返回退出码 2。不要在别处 `sys.exit()`。
- `stats.py` 里只放纯函数，不访问数据库。取数据用 `store.list_all()`，再交给统计函数。
- 分类统计的排序规则：金额从大到小，金额相同按分类名。

## 5. 试过但不行的路

- `cli._parse_limit()` 最初用 `str.isdigit()` 判断条数是不是正整数：它会放过"²"这类字符，随后 `int()` 转换时程序直接崩溃。已改成先 `int()` 再捕获 `ValueError`。以后校验数字输入都用这个写法。

## 6. 已知问题

- `list` 没有分页，记录很多时只能靠 `-n` 控制条数。不在本期范围内。

## 7. 待确认的事

- 统计结果要不要显示各分类的占比？`docs/spec.md` 写的是本期不显示，如果想加需要先改需求。
