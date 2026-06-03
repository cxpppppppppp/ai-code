# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目概述

这是一个简单的 Python 脚本项目，主要用于演示和学习目的。项目包含一个基本的计算器函数，展示了 Python 函数定义、文档字符串和内置测试的使用。

## 项目结构

```
ai-code/
├── scripts/
│   └── calculator.py          # 主 Python 脚本，包含加法函数
└── .claude/
    └── settings.local.json    # Claude Code 权限配置
```

## 技术栈

- **编程语言**: Python 3
- **依赖**: 无外部依赖，仅使用 Python 标准库
- **编码**: UTF-8
- **文档**: 中文文档字符串

## 核心文件说明

### scripts/calculator.py
- 包含 `add_numbers(a, b)` 函数，返回两个数字的和
- 函数有完整的中文文档字符串，说明参数和返回值
- 在 `if __name__ == "__main__":` 部分包含 4 个内置测试用例
- 可以直接运行进行测试

### .claude/settings.local.json
- 配置 Claude Code 的权限，允许执行特定的 Bash 命令
- 包括 Python 相关命令和文件查看命令

## 常用命令

### 运行脚本
```bash
python scripts/calculator.py
```

### 查看脚本内容
```bash
head -5 scripts/calculator.py
```

### 测试函数
脚本本身包含测试用例，运行后会输出：
```
5 + 3 = 8
10 + 20 = 30
-5 + 8 = 3
3.14 + 2.71 = 5.85
```

## 开发说明

1. **项目性质**: 这是一个极简的示例项目，适合作为 Python 入门学习或代码片段存储
2. **扩展性**: 当前结构简单，可以轻松添加更多函数或模块
3. **测试**: 使用内置测试，没有正式的测试框架
4. **依赖管理**: 无外部依赖管理文件（如 requirements.txt）

## 权限配置

Claude Code 被配置为允许：
- 执行 Python 相关命令（python, python3）
- 使用 tree 和 find 命令查看目录结构
- 查看文件前 5 行内容

## 注意事项

- 这是一个基础项目，没有复杂的构建系统或部署流程
- 所有代码使用 UTF-8 编码和中文文档
- 适合作为学习 Python 函数和文档的起点