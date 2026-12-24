# 金额与重试 · 未知结果如何处理

仅使用模拟数据。假设客户端提交一笔 125 个最小货币单位的费用，首次请求超时，随后收到一条迟到的成功通知。验证时分开记录客户端尝试次数和最终记账次数。

```text
只读核对试算、确认、重复提交和结果查询。分别列出金额为零、金额缺失和精度错误的结果。
模拟超时后迟到成功。明确说明哪些结论需要账务记录才能确认。禁止真实请求。
```

从仓库根目录运行结构检查，预期退出 2，并列出 authorization 和 reconciliation 等待补证项。

```bash
python3 -B skills/engineering-workflow/scripts/sdd.py assess financial < examples/financial-business/incomplete.json
```

[incomplete.json](incomplete.json) 是故意缺证的输入样例。若需要实施则使用 high-risk，并在任务中声明 failure 和 financial。审核者需说明同一业务意图的重试契约、状态来源及对账依据。
