# RM-01 CFe-Checker 检查工具

## 简介

一个用于检查RM-01 CFe-B存储卡的工具，可以扫描并显示已安装的模型。

## 功能

**扫描模型文件夹**
   - 扫描 `rm01models/dev/llm/` 目录下的LLM模型
   - 扫描 `rm01models/dev/embedding/` 目录下的Embedding模型
   - 扫描 `rm01models/dev/reranker/` 目录下的Reranker模型

## 使用方法

```bash
python3 main.py
```

## 系统要求

- Linux操作系统
- Python 3.6+
- 需要CFe-B卡已正确挂载

## 注意事项

- 程序会自动查找 `/dev/sda` 设备
- 如果CFe-B卡挂载在其他设备上，程序会尝试自动检测
- 确保分区已正确挂载

