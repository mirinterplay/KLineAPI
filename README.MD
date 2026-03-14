# KLineAPI — 数据访问接口模块说明

## 1. 模块概述

KLineAPI 是 KLine 系统中的数据访问接口模块，用于向上层模块提供统一的数据查询接口。

KLineAPI 不负责数据采集，不负责数据存储，不直接访问数据库，只负责：

* HTTP API 调用
* 数据查询接口封装
* 数据转换
* 数据缓存
* 重试机制
* 多后端服务适配
* 统一接口封装

所有上层模块必须通过 KLineAPI 获取数据，不允许直接访问数据库或 KLineDB 内部代码。

KLineAPI 在系统中的角色类似：

* Client SDK
* Data Access Layer
* Facade API
* Service Client

目的是隐藏后端服务实现，使上层模块与数据库和后端服务解耦。

---

## 2. 在系统架构中的位置

```
KLineLab / KLineAlpha / KLineBacktest / KLineDash
                    ↑
                 KLineAPI
                    ↑
                HTTP REST
                    ↑
                 KLineDB
                    ↑
                  MySQL
```

依赖规则：

* KLineAPI → KLineDB (HTTP)
* 上层模块 → KLineAPI
* 上层模块 ❌ 不允许访问 KLineDB
* 上层模块 ❌ 不允许访问数据库

设计目标：

* 解耦数据库
* 解耦后端服务
* 支持远程服务器
* 支持缓存
* 支持未来扩展

---

## 3. 模块职责

KLineAPI 负责：

### 3.1 行情数据查询

* 日线
* 分钟线
* 周线
* 月线

示例接口：

```
get_kline()
get_kline_batch()
get_kline_range()
get_kline_multi()
```

---

### 3.2 交易日历

```
get_trade_calendar()
is_trade_day()
next_trade_day()
prev_trade_day()
```

---

### 3.3 股票列表

```
get_stock_list()
get_stock_info()
get_stock_basic()
```

---

### 3.4 指数数据

```
get_index_kline()
get_index_list()
```

---

### 3.5 因子数据（可选）

```
get_factor()
get_factor_batch()
```

---

### 3.6 批量查询接口

用于回测 / 因子 / Lab

```
get_kline_multi()
get_kline_by_date()
get_kline_panel()
```

---

### 3.7 缓存支持

KLineAPI 可以提供缓存层：

* memory cache
* file cache
* parquet cache

目的：

* 提高速度
* 减少 HTTP 请求
* 减少数据库压力

---

### 3.8 后端服务适配

未来可能支持多个后端服务：

* 本地 KLineDB
* 远程 KLineDB
* Docker KLineDB
* 云服务器 KLineDB
* 多实例 KLineDB

KLineAPI 负责适配不同服务地址。

---

### 3.9 HTTP Client 封装

KLineAPI 负责：

* base_url
* request
* retry
* timeout
* error handling

不允许在上层模块直接写 requests。

---

## 4. 目录结构

推荐结构：

```
KLineAPI/

    api/
        kline.py
        calendar.py
        stock.py
        index.py
        factor.py

    client/
        base_client.py
        http_client.py

    cache/
        memory.py
        file.py

    utils/
        dataframe.py
        request.py

    config/
        settings.py

    tests/
```

说明：

| 目录     | 作用       |
| ------ | -------- |
| api    | 对外接口     |
| client | HTTP 客户端 |
| cache  | 缓存       |
| utils  | 工具       |
| config | 配置       |
| tests  | 测试       |

注意：

不再包含 backend/mysql.py
因为数据库在 KLineDB 中。

---

## 5. API 设计原则

### 5.1 不暴露数据库结构

禁止：

```
SELECT * FROM kline_daily
```

允许：

```
get_kline(symbol, start, end)
```

---

### 5.2 不允许访问数据库

禁止：

```
sqlalchemy
pymysql
repository
models
```

所有数据必须来自 HTTP API。

---

### 5.3 不允许业务逻辑

KLineAPI 只做数据访问，不做分析。

禁止：

* 因子计算
* 回测
* 策略
* 统计
* 信号生成

---

### 5.4 接口稳定

上层模块依赖 API。

API 一旦发布，应尽量保持兼容。

---

### 5.5 支持远程服务

必须支持：

```
localhost
LAN server
cloud server
docker server
```

通过配置 base_url。

---

## 6. 示例接口

### 6.1 获取K线

```python
from kline_api import KLineAPI

api = KLineAPI()

df = api.get_kline(
    symbol="000001",
    start="2015-01-01",
    end="2024-01-01",
    freq="1d"
)
```

内部流程：

```
KLineAPI → HTTP → KLineDB → MySQL
```

---

### 6.2 获取交易日历

```python
api.get_trade_calendar(
    start="2010-01-01",
    end="2024-01-01"
)
```

---

### 6.3 获取多股票

```python
api.get_kline_multi(
    symbols=["000001", "000002"],
    start="2020-01-01",
    end="2024-01-01"
)
```

---

## 7. 与其它模块关系

| 模块            | 关系    |
| ------------- | ----- |
| KLineDB       | 后端服务  |
| KLineLab      | 使用API |
| KLineAlpha    | 使用API |
| KLineBacktest | 使用API |
| KLineDash     | 使用API |

依赖方向：

```
Lab → API
Alpha → API
Backtest → API
Dash → API

API → HTTP → DB
```

---

## 8. 编码规范

* 不直接访问数据库
* 不直接访问 FastAPI routes
* 不直接写 requests 在上层模块
* API 层统一访问
* API 返回 DataFrame / dict
* API 不包含策略逻辑
* API 不包含统计逻辑
* API 可缓存
* API 可扩展
* API 可切换服务器

---

## 9. 模块目标

KLineAPI 的目标是：

* 提供统一数据接口
* 隐藏后端服务
* 隐藏数据库结构
* 支持远程访问
* 支持缓存
* 支持高性能查询
* 支持未来扩展
* 支持多服务器

---

# 10. 数据请求接口设计

为了支持下游模块（KLineLab / KLineAlpha / KLineBacktest / KLineDash）的数据分析需求，
KLineAPI 必须提供统一、稳定、可扩展的数据请求接口。

接口设计遵循原则：

* 支持单股票查询
* 支持多股票查询
* 支持横截面查询
* 支持区间查询
* 支持面板数据
* 支持回测批量请求
* 支持缓存
* 支持未来扩展

所有数据必须通过 KLineAPI 获取。

---

## 10.1 K线数据接口

K线数据是系统最核心的数据类型。

必须支持：

* 单股票区间
* 多股票区间
* 单日横截面
* 面板数据
* 最新K线
* 复权数据
* 字段选择

### 10.1.1 获取单股票K线

```
get_kline(symbol, start, end, freq="1d", adjust=None, fields=None)
```

示例：

```python
df = api.get_kline(
    symbol="000001",
    start="2015-01-01",
    end="2024-01-01",
    freq="1d",
    adjust="qfq"
)
```

用途：

* 单股票分析
* 特征提取
* 可视化
* 信号研究

---

### 10.1.2 获取多股票K线

```
get_kline_multi(symbols, start, end, freq="1d")
```

示例：

```python
df = api.get_kline_multi(
    symbols=["000001", "000002"],
    start="2020-01-01",
    end="2024-01-01"
)
```

用途：

* 因子研究
* 回测
* 横截面分析

返回建议：

```
MultiIndex DataFrame
index = [date, symbol]
```

---

### 10.1.3 获取某一天全部股票

```
get_kline_by_date(date, freq="1d")
```

示例：

```python
df = api.get_kline_by_date("2023-05-10")
```

用途：

* 横截面因子
* 涨跌统计
* 选股
* 市场状态分析

这是非常重要的接口。

---

### 10.1.4 获取面板数据

```
get_kline_panel(symbols, start, end, freq="1d")
```

示例：

```python
panel = api.get_kline_panel(
    symbols=["000001", "000002"],
    start="2020-01-01",
    end="2024-01-01"
)
```

返回建议：

```
date × symbol × field
```

用途：

* 因子计算
* 机器学习
* 回测
* 时间序列分析

---

### 10.1.5 获取最新K线

```
get_latest_kline(symbol, freq="1d")
```

示例：

```python
df = api.get_latest_kline("000001")
```

用途：

* 实时分析
* 调试
* 信号检测

---

### 10.1.6 复权支持

必须支持：

```
adjust=None
adjust="qfq"
adjust="hfq"
```

示例：

```python
api.get_kline(
    "000001",
    "2010-01-01",
    "2024-01-01",
    adjust="qfq"
)
```

用途：

* 长期分析
* 回测
* 收益计算

---

### 10.1.7 字段选择

必须支持字段选择：

```
fields=["open","close","high","low","volume"]
```

示例：

```python
api.get_kline(
    "000001",
    "2020-01-01",
    "2024-01-01",
    fields=["close", "volume"]
)
```

用途：

* 减少数据量
* 提高速度

---

## 10.2 交易日历接口

交易日历用于：

* 回测
* 因子
* 时间对齐
* 数据补齐

### 10.2.1 获取交易日历

```
get_trade_calendar(start, end)
```

示例：

```python
days = api.get_trade_calendar(
    start="2010-01-01",
    end="2024-01-01"
)
```

---

### 10.2.2 判断交易日

```
is_trade_day(date)
```

示例：

```python
api.is_trade_day("2023-05-10")
```

---

### 10.2.3 下一个交易日

```
next_trade_day(date)
```

示例：

```python
api.next_trade_day("2023-05-10")
```

---

### 10.2.4 上一个交易日

```
prev_trade_day(date)
```

示例：

```python
api.prev_trade_day("2023-05-10")
```

---

## 10.3 股票列表接口

用于：

* 回测股票池
* 横截面研究
* 股票过滤

### 10.3.1 获取股票列表

```
get_stock_list()
```

示例：

```python
stocks = api.get_stock_list()
```

---

### 10.3.2 获取股票信息

```
get_stock_info(symbol)
```

示例：

```python
info = api.get_stock_info("000001")
```

建议字段：

```
symbol
name
market
list_date
delist_date
```

---

### 10.3.3 获取基础信息

```
get_stock_basic()
```

示例：

```python
df = api.get_stock_basic()
```

---

## 10.4 指数数据接口

用于：

* 基准收益
* 超额收益
* 市场趋势

### 10.4.1 获取指数列表

```
get_index_list()
```

示例：

```python
api.get_index_list()
```

---

### 10.4.2 获取指数K线

```
get_index_kline(symbol, start, end)
```

示例：

```python
api.get_index_kline(
    "000300",
    "2010-01-01",
    "2024-01-01"
)
```

---

## 10.5 批量接口（回测必须）

回测必须支持批量查询。

必须提供：

```
get_kline_multi
get_kline_panel
get_kline_by_date
```

否则回测性能会很差。

---

## 10.6 缓存支持

KLineAPI 可以提供缓存层：

* memory cache
* file cache
* parquet cache

目的：

* 减少 HTTP 请求
* 提高速度
* 减少数据库压力

示例：

```
enable_cache=True
```

---

## 10.7 未来扩展接口

未来可能需要：

```
get_factor()
get_finance()
get_industry()
get_concept()
get_limit_up()
get_money_flow()
```

KLineAPI 必须允许扩展新接口。

---

## 10.8 接口设计目标

KLineAPI 的接口必须支持：

* 单股票分析
* 多股票分析
* 横截面分析
* 时间序列分析
* 因子研究
* 回测系统
* 可视化系统
* 机器学习

---

# 11. 接口实现策略

KLineAPI 的接口规范可以先定义完成，
KLineDB 可以逐步实现接口功能。

允许存在以下情况：

* KLineAPI 已定义接口
* KLineDB 尚未实现接口

这种情况下必须遵循统一规则。

---

## 11.1 接口优先原则

开发顺序：

```
1. 定义 KLineAPI 接口规范
2. 固定函数签名
3. KLineAPI 实现调用封装
4. KLineDB 逐步实现接口
5. 未实现接口返回错误
```

不允许：

```
边写接口边改接口
上层直接访问数据库
绕过 API
```

接口规范一旦确定，应尽量保持稳定。

---

## 11.2 未实现接口的处理方式

如果 KLineDB 尚未实现某接口，必须返回：

HTTP 501

示例：

```python
raise HTTPException(
    status_code=501,
    detail="Not implemented"
)
```

不允许返回错误格式不统一的数据。

---

## 11.3 KLineAPI 的处理方式

当后端返回未实现错误时，KLineAPI 应抛出异常。

示例：

```python
def get_kline_panel(...):

    r = self.get("/kline/panel")

    if r.status_code == 501:
        raise NotImplementedError(
            "get_kline_panel not implemented"
        )

    return to_dataframe(r)
```

这样可以保证接口结构稳定。

---

## 11.4 禁止在 KLineAPI 中实现后端逻辑

KLineAPI 不允许：

```
写 SQL
访问数据库
导入 repository
导入 ORM
实现数据查询逻辑
```

所有真实数据逻辑必须在 KLineDB 中实现。

---

## 11.5 渐进式实现策略

KLineDB 可以逐步实现接口。

推荐顺序：

第一阶段：

```
get_kline
get_kline_multi
get_kline_by_date
get_trade_calendar
get_stock_list
get_stock_info
```

第二阶段：

```
get_kline_panel
get_index_kline
get_index_list
```

第三阶段：

```
get_factor
get_finance
get_industry
get_money_flow
```

这种方式可以保证系统可持续扩展。

---

## 11.6 设计目标

接口实现策略的目标：

* 保证 API 稳定
* 支持渐进开发
* 避免分层混乱
* 避免重复逻辑
* 支持长期扩展


KLineAPI 是整个 KLine 系统的数据访问核心层和契约层。
