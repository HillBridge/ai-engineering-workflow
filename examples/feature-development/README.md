# 常规需求 · 搜索后重置分页

试用场景是一张清单表。初始页码为 3，用户在筛选栏输入 `blue`。只有点击搜索才请求第一页。下方示例仅检查分流。

```bash
echo '{"mode":"auto","size":"standard"}' | python3 -B skills/engineering-workflow/scripts/next_step.py
```

预期 `next` 为 `feature-development`。

```text
实现清单搜索。区分草稿筛选值和已经应用的筛选值。输入时不查询。
点击搜索后只发一次第一页请求，翻页复用已应用条件。覆盖延迟和空列表，不提交。
```

| 用户动作 | 期望 |
| --- | --- |
| 输入 blue | 保留现有结果，无新请求 |
| 点击搜索 | 出现一次 page=1 的请求 |
| 改为 green 但未搜索，然后翻页 | 继续使用 blue |
| 蓝色结果迟于已提交的绿色结果返回 | 保持绿色结果 |
