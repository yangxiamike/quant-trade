# 量化数据存储系统文档

## 项目概述

该项目是一个量化交易数据存储系统，用于获取、清洗和存储股票市场数据。系统采用模块化设计，支持多种时间周期的数据管理。

## 项目结构

```
quant-data-store/
├── src/                    # 源代码目录
│   ├── config/            # 配置文件
│   ├── database/          # 数据库操作
│   ├── fetchers/          # 数据获取
│   ├── updaters/          # 数据更新
│   ├── cleaners/          # 数据清洗
│   └── utils/             # 工具函数
├── data/                  # 数据存储
├── logs/                  # 日志文件
└── tests/                 # 测试文件
```

## 核心功能

### 1. 数据存储设计
- 按股票代码分别存储数据
- 每只股票一个独立的SQLite数据库文件
- 支持多个时间周期的数据表

### 2. 主要模块

#### 数据获取器 (Fetchers)
- 支持多数据源接入
- 处理API调用限制
- 统一数据格式

#### 数据清洗器 (Cleaners)
- 去除重复数据
- 处理缺失值
- 异常值检测

#### 数据更新器 (Updaters)
- 定时更新功能
- 增量更新策略
- 异常处理机制

#### 数据库管理 (Database)
- 数据库初始化
- 数据存取操作
- 查询优化

## 使用方法

### 1. 环境配置
```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
.\venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
```

### 2. 初始化数据
```bash
# 运行初始化脚本
python src/init_fetch.py
```

### 3. 启动更新服务
```bash
# 运行更新服务
python src/update_data.py
```

## 数据库结构

每个股票的数据库包含多个时间周期的表：

- kline_1m: 1分钟K线数据
- kline_5m: 5分钟K线数据
- kline_15m: 15分钟K线数据
- kline_1h: 1小时K线数据
- kline_4h: 4小时K线数据
- kline_1d: 日线数据

表结构：
```sql
CREATE TABLE kline_{timeframe} (
    timestamp INTEGER PRIMARY KEY,
    open REAL NOT NULL,
    high REAL NOT NULL,
    low REAL NOT NULL,
    close REAL NOT NULL,
    volume REAL NOT NULL,
    amount REAL NOT NULL
)
```

## 开发指南

### 添加新数据源
1. 在 `fetchers` 目录下创建新的获取器类
2. 实现 `BaseFetcher` 的抽象方法
3. 在配置文件中添加相应的API配置

### 自定义清洗规则
1. 在 `cleaners` 目录下创建新的清洗器类
2. 继承 `BaseCleaner` 并实现清洗逻辑

## 注意事项
1. 确保API密钥正确配置
2. 定期备份数据文件
3. 监控日志文件
4. 注意磁盘空间使用情况

## 测试
```bash
# 运行所有测试
cd tests
python -m pytest -v
```

## 维护和监控
- 查看日志: `logs/app.log`
- 检查数据文件: `data/stocks/`
- 监控更新状态

## 扩展计划
1. 支持更多资产类型
2. 优化数据存储结构
3. 添加数据分析功能
4. 实现分布式存储