# pairwise-calendar-rrule-expand

## 领域

应用开发

## 主题

重复日程展开与跨时区例外

## 说明

例外按单次覆盖、展开按事件时区锚定、提醒按版本重建。

## 目录

- `web/__init__.py`
- `web/rrule.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_rrule.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
