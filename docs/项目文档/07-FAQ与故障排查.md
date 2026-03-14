# FAQ 与故障排查

## 1. 常见问题

### 1.1 `ModuleNotFoundError: No module named 'kline_api'`

现象：
- 在项目根目录外直接运行脚本时报错。

处理：
1. 进入项目根目录执行命令
2. 优先使用仓库内示例脚本（已内置路径处理）

示例：

```bash
cd /home/paperminer/KLineAPI
python examples/minimal_demo.py
```

### 1.2 `ConnectionError` / `Failed to establish a new connection`

现象：
- 无法连接 `KLINE_API_BASE_URL` 指向的后端地址。

处理顺序：
1. 检查后端服务是否运行
2. 检查地址和端口是否正确
3. 检查本机网络/防火墙策略
4. 用 `curl` 验证 `/healthz`、`/openapi.json`

### 1.3 `HTTPError: 404`

现象：
- 请求路由不存在。

处理：
1. 先执行 `python scripts/route_probe.py`
2. 核对 SDK 与后端路由是否一致
3. 若后端升级，更新 `04-接口映射与兼容说明.md`

### 1.4 `HTTPError: 405`

现象：
- HTTP 方法不匹配。

典型场景：
- `/kline/panel` 需要 `POST`，不能用 `GET`

处理：
- 使用 SDK 的 `get_kline_panel`，不要手写错误 method

### 1.5 `HTTPError: 422`

现象：
- 参数校验失败。

典型场景：
- panel 的 `symbols` 传成字符串而不是 `list[str]`
- 单股票接口使用了错误参数名（应为 `code`）

处理：
1. 检查参数类型与字段名
2. 对照 `04-接口映射与兼容说明.md`

### 1.6 `NotImplementedError`

现象：
- SDK 抛出未实现异常。

含义：
- 后端返回了 `501`，或 SDK 显式标注当前不可用能力

当前已知可能项：
- `get_index_list`
- `get_index_kline`

处理：
- 作为预期行为记录，不应静默吞掉异常

## 2. 快速排查流程（建议）

1. 路由探测：

```bash
python scripts/route_probe.py
```

2. 主联调：

```bash
python scripts/smoke_check.py
```

3. 示例验证：

```bash
python examples/minimal_demo.py
python examples/minimal_demo_dataframe.py
```

4. 若仍失败，保留以下信息用于定位：
- 失败接口名
- 请求参数
- 后端状态码
- 异常堆栈
- 当日联调时间（例如 2026-03-14）

## 3. 排查结论记录建议

建议每次故障按固定模板记录：
- 问题描述
- 复现步骤
- 期望行为
- 实际行为
- 根因
- 修复动作
- 回归验证结果
