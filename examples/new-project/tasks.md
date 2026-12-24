# 导入任务

```json
{
  "mode": "full",
  "tasks": [
    {
      "id": "TASK-001",
      "title": "按顺序清理清单",
      "reqs": ["REQ-001"],
      "depends": [],
      "files": ["items.py", "test_items.py"],
      "cross_review": true,
      "checks": {
        "behavior": "test_order 保留首次顺序与大小写",
        "failure": "test_blank 无有效项时返回空列表"
      }
    }
  ]
}
```
