<p align="center">
  <a href="https://github.com/gitstq/ChatClone-CLI">
    <img src="https://img.shields.io/badge/ChatClone--CLI-v1.0.0-blue?style=for-the-badge" alt="Version">
  </a>
  <a href="https://www.python.org/downloads/">
    <img src="https://img.shields.io/badge/Python-3.8+-green?style=flat-square&logo=python" alt="Python 3.8+">
  </a>
  <a href="https://github.com/gitstq/ChatClone-CLI/blob/main/LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-yellow?style=flat-square" alt="MIT License">
  </a>
  <a href="https://github.com/gitstq/ChatClone-CLI">
    <img src="https://img.shields.io/badge/Zero_Dependencies-✓-success?style=flat-square" alt="Zero Dependencies">
  </a>
  <a href="https://github.com/gitstq/ChatClone-CLI">
    <img src="https://img.shields.io/badge/Tests-40_Passing-brightgreen?style=flat-square" alt="Tests">
  </a>
</p>

<h1 align="center">🎭 ChatClone-CLI</h1>

<p align="center">
  <b>轻量级 AI 聊天风格克隆与分析引擎</b><br>
  <i>Lightweight AI Chat Style Cloning & Analysis Engine</i>
</p>

<p align="center">
  <a href="#-项目介绍"><b>简体中文</b></a> ·
  <a href="#-繁體中文"><b>繁體中文</b></a> ·
  <a href="#-english"><b>English</b></a>
</p>

---

<a id="-项目介绍"></a>

## 🎉 项目介绍

**ChatClone-CLI** 是一款零外部依赖的轻量级命令行工具，专注于从聊天记录中提取个人写作风格特征，并生成模仿该风格的文本。它不仅是一个风格分析器，更是一个理解"你如何说话"的智能引擎。

### 🔥 解决的核心痛点

| 痛点 | ChatClone-CLI 的方案 |
|------|---------------------|
| 聊天记录中包含大量**隐私敏感信息** | 内置**隐私脱敏引擎**，自动识别并遮蔽手机号、邮箱、身份证、银行卡、IP 地址、地址等 |
| 现有工具依赖庞大，安装复杂 | **纯 Python 3.8+**，零外部依赖，`pip install` 即用 |
| 多平台聊天记录格式不统一 | 支持**微信、Telegram、QQ、WhatsApp、通用格式**五大平台导入 |
| 风格分析停留在表面 | 深度提取**词汇丰富度、句式模式、语气特征、表情习惯、活跃时段**等 20+ 维度 |
| 缺乏直观的展示方式 | 内置**彩色 TUI 仪表盘**，终端中即可呈现专业级分析报告 |

### ✨ 差异化亮点

- **🔒 隐私优先**：所有数据处理均在本地完成，隐私脱敏引擎覆盖 7 大类敏感信息，从源头保护用户隐私
- **🎨 风格指纹**：通过 20+ 维度特征提取，生成独一无二的"风格签名"（Style Signature）
- **📊 双人对比**：支持两份聊天记录的风格对比，量化相似度评分
- **🚀 极致轻量**：整个项目零外部依赖，单文件即可运行，适合嵌入任何 Python 工作流
- **🧪 质量保障**：40 个单元测试全部通过，覆盖核心功能模块

---

<a id="-核心特性"></a>

## ✨ 核心特性

### 🧠 智能风格分析
从聊天记录中提取 **20+ 维度**的写作风格特征，包括但不限于：
- **词汇分析**：词频统计、词汇丰富度、高频词 Top 30、常用短语
- **句式模式**：平均句长、段落长度、问号/感叹号/省略号使用频率
- **语气特征**：正式度评分、情感倾向（-1 到 +1）、幽默指数
- **表达习惯**：问候语、告别语、口头禅、填充词
- **社交模式**：链接/提及/标签使用频率、中英文混用比例
- **时间规律**：活跃时段分析、消息频率分布

### 🎭 风格克隆生成
基于学习到的风格特征，生成模仿目标人物写作风格的文本：
- **语气自适应**：根据风格档案自动检测主导语气（积极/中性/提问/热情/沉思）
- **模板驱动**：5 种语气模板，结合风格特征动态填充
- **风格变换**：自动应用语气词、表情、标点习惯等风格特征
- **置信度评分**：为每条生成消息提供风格匹配置信度

### 🛡️ 隐私脱敏引擎
自动识别并遮蔽 **7 大类**敏感信息：

| 类型 | 遮蔽规则 | 示例 |
|------|---------|------|
| 📱 手机号 | 保留前3后4位 | `138****5678` |
| 📧 邮箱 | 保留首尾字符 | `t***t@example.com` |
| 🪪 身份证 | 保留前4后4位 | `1101********1234` |
| 💳 银行卡 | 保留前4后4位 | `6222********9012` |
| 🌐 IP 地址 | 完全遮蔽 | `***.***.***.xxx` |
| 🏠 地址 | 保留前3字符 | `北京市**********` |
| 🔑 敏感关键词 | 遮蔽后续内容 | `密码**********` |

### 📥 多平台导入
支持主流聊天平台的聊天记录导入：

| 平台 | 支持格式 | 说明 |
|------|---------|------|
| 💬 微信 | JSON / TXT | 支持微信导出的 JSON 和 TXT 格式 |
| ✈️ Telegram | JSON | 支持 Telegram 的 `result.json` 导出 |
| 🐧 QQ | TXT | 支持 QQ 聊天记录 TXT 导出 |
| 📱 WhatsApp | TXT | 支持 WhatsApp 的 TXT 导出格式 |
| 📄 通用 | JSON / CSV / TXT | 自动检测格式，灵活适配 |

### 🖥️ 彩色 TUI 仪表盘
终端内呈现专业级分析报告，支持：
- **进度条可视化**：词汇丰富度、正式度、情感倾向等指标
- **颜色编码评分**：绿色（高）/ 黄色（中）/ 红色（低）
- **风格对比面板**：双人风格对比，直观展示差异与共性
- **隐私脱敏报告**：展示各类敏感信息的遮蔽统计

---

<a id="-快速开始"></a>

## 🚀 快速开始

### 环境要求

- **Python 3.8+**（无其他依赖）

### 安装

```bash
# 从 PyPI 安装（推荐）
pip install chatclone-cli

# 或从源码安装
git clone https://github.com/gitstq/ChatClone-CLI.git
cd ChatClone-CLI
pip install -e .
```

### 一分钟体验

```bash
# 运行交互式 Demo（内置示例数据，无需准备文件）
chatclone demo
```

### 基本使用

```bash
# 分析聊天风格
chatclone analyze chat.json

# 生成模仿风格的文本
chatclone clone chat.json --prompt "今天学了新东西" --count 5

# 对比两个人的聊天风格
chatclone compare alice_chat.json bob_chat.json

# 生成完整分析报告
chatclone report chat.json

# 从微信导入聊天记录
chatclone import wechat --input wechat_export.json --output standardized.json
```

---

<a id="-详细使用指南"></a>

## 📖 详细使用指南

### 1. `chatclone analyze` — 风格分析

分析聊天记录中的写作风格特征，输出风格档案。

```bash
# 基本用法
chatclone analyze <input_file>

# 指定输出格式（JSON / TXT / CSV）
chatclone analyze chat.json --format json

# 指定输出文件路径
chatclone analyze chat.json --format txt --output analysis_report.txt
```

**输出内容**：词汇统计、句式模式、表情使用、语气分析、社交模式、活跃时段、Top 词汇排行等完整风格档案。

### 2. `chatclone clone` — 风格克隆

学习目标人物的写作风格，生成模仿该风格的文本。

```bash
# 基本用法（默认生成 5 条消息）
chatclone clone <input_file>

# 指定生成主题
chatclone clone chat.json --prompt "周末去爬山"

# 指定生成数量
chatclone clone chat.json --count 10

# 保存生成结果
chatclone clone chat.json --prompt "今天学了新东西" --count 5 --output generated.json
```

**输出内容**：生成的文本消息、风格匹配置信度、命中的风格模式标签。

### 3. `chatclone compare` — 风格对比

对比两份聊天记录的写作风格差异。

```bash
# 对比两个聊天记录文件
chatclone compare alice_chat.json bob_chat.json
```

**输出内容**：相似度评分（0-1）、关键差异指标、共同风格特征。评分解读：
- `>= 0.8`：高度相似，可能为同一人或风格极为接近
- `>= 0.6`：较为相似，存在部分共同写作习惯
- `>= 0.4`：中等相似，风格有一定重叠
- `< 0.4`：差异显著，写作风格截然不同

### 4. `chatclone import` — 平台导入

将各平台导出的聊天记录转换为统一的 JSON 格式，并自动进行隐私脱敏。

```bash
# 从微信导入
chatclone import wechat --input wechat_data.json --output chat_standardized.json

# 从 Telegram 导入
chatclone import telegram --input result.json --output telegram_chat.json

# 从 QQ 导入
chatclone import qq --input qq_chat.txt --output qq_chat.json

# 从 WhatsApp 导入
chatclone import whatsapp --input whatsapp.txt --output whatsapp_chat.json

# 通用格式导入（自动检测 JSON/CSV/TXT）
chatclone import generic --input raw_chat.txt --output generic_chat.json
```

**输入文件格式说明**：

微信 JSON 格式：
```json
[
  {
    "sender": "张三",
    "content": "今天天气不错",
    "createTime": 1700000000
  }
]
```

通用 JSON 格式：
```json
[
  {
    "sender": "Alice",
    "content": "Hello!",
    "timestamp": 1700000000
  }
]
```

通用 TXT 格式：
```
[2024-01-01 12:00] Alice: Hello!
[2024-01-01 12:01] Bob: Hi there!
```

### 5. `chatclone report` — 完整报告

生成包含隐私脱敏、风格分析、多人对比的完整分析报告。

```bash
# 生成完整报告
chatclone report chat.json

# 指定输出路径
chatclone report chat.json --output full_report.json
```

**报告内容**：隐私脱敏统计 + 所有发言者的风格档案 + 多人风格交叉对比。

### 6. `chatclone demo` — 交互式演示

使用内置示例数据，展示所有核心功能。

```bash
# 运行交互式 Demo
chatclone demo
```

**演示内容**：示例聊天预览 → Alice 风格分析 → 风格克隆生成 → Alice vs Bob 风格对比 → 隐私脱敏演示。

---

<a id="-设计思路与迭代规划"></a>

## 💡 设计思路与迭代规划

### 🎯 设计哲学

1. **隐私即默认**：所有数据处理在本地完成，导入时自动脱敏，不依赖任何外部服务
2. **零依赖原则**：纯 Python 标准库实现，避免引入第三方依赖带来的安全和兼容性问题
3. **可解释性**：每个分析维度都有明确的含义和可视化展示，不做"黑盒"分析
4. **渐进式复杂度**：从 `demo` 一键体验到 `report` 深度分析，满足不同层次需求

### 🏗️ 技术选型

| 决策点 | 选择 | 理由 |
|--------|------|------|
| 语言 | Python 3.8+ | 生态丰富、文本处理能力强、跨平台 |
| 依赖管理 | 零外部依赖 | 降低安装门槛、提升安全性、简化部署 |
| 分词策略 | 中文 bigram + 英文空格分词 | 无需额外分词库，兼顾中英文处理 |
| 风格生成 | 模板驱动 + 随机组合 | 轻量、可控、可解释，避免引入 LLM 依赖 |
| 终端 UI | ANSI 转义码 | 零依赖实现彩色输出，兼容主流终端 |

### 📅 迭代规划

- [x] **v1.0.0** — 核心功能：风格分析、风格克隆、隐私脱敏、多平台导入、TUI 仪表盘、风格对比
- [ ] **v1.1.0** — 增强分析：上下文感知分析、对话角色识别、情感时间序列
- [ ] **v1.2.0** — 导出增强：HTML/PDF 报告导出、图表可视化
- [ ] **v2.0.0** — 智能升级：可选 LLM 后端接入、深度风格学习、多语言优化

---

<a id="-安装与部署指南"></a>

## 📦 安装与部署指南

### 方式一：pip 安装（推荐）

```bash
pip install chatclone-cli
```

安装完成后即可在任意终端使用 `chatclone` 命令。

### 方式二：从源码安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/ChatClone-CLI.git
cd ChatClone-CLI

# 安装（开发模式）
pip install -e .
```

### 方式三：直接运行（无需安装）

```bash
git clone https://github.com/gitstq/ChatClone-CLI.git
cd ChatClone-CLI
python -m chatclone --help
python -m chatclone demo
```

### 验证安装

```bash
# 查看版本
chatclone --version

# 查看帮助
chatclone --help

# 运行测试
python -m unittest tests.test_chatclone -v
```

### 系统兼容性

| 操作系统 | 支持状态 |
|---------|---------|
| 🪟 Windows | ✅ 完全支持 |
| 🐧 Linux | ✅ 完全支持 |
| 🍎 macOS | ✅ 完全支持 |

---

<a id="-贡献指南"></a>

## 🤝 贡献指南

我们欢迎并感谢所有形式的贡献！无论是提交 Bug、改进文档，还是贡献新功能。

### 开发环境搭建

```bash
# 1. Fork 并克隆仓库
git clone https://github.com/<your-username>/ChatClone-CLI.git
cd ChatClone-CLI

# 2. 安装开发模式
pip install -e .

# 3. 运行测试，确保全部通过
python -m unittest tests.test_chatclone -v

# 4. 验证 CLI 功能
python -m chatclone demo
```

### 贡献流程

1. **Fork** 本仓库
2. 创建特性分支：`git checkout -b feat/your-feature`
3. 进行开发并编写测试
4. 运行测试确保通过：`python -m unittest tests.test_chatclone -v`
5. 提交代码（遵循 [Conventional Commits](https://www.conventionalcommits.org/) 规范）
6. 推送到远程分支：`git push origin feat/your-feature`
7. 提交 Pull Request

### Commit 规范

| 前缀 | 用途 | 示例 |
|------|------|------|
| `feat:` | 新功能 | `feat: add WhatsApp importer` |
| `fix:` | Bug 修复 | `fix: correct Chinese tokenizer` |
| `docs:` | 文档更新 | `docs: update README` |
| `refactor:` | 代码重构 | `refactor: simplify parser logic` |
| `test:` | 测试相关 | `test: add privacy sanitizer tests` |
| `chore:` | 构建/工具 | `chore: update pyproject.toml` |

### 项目结构

```
ChatClone-CLI/
├── chatclone/
│   ├── __init__.py          # 包初始化
│   ├── __main__.py          # CLI 入口
│   ├── core/
│   │   ├── models.py        # 数据模型
│   │   ├── parser.py        # 聊天记录解析器
│   │   └── engine.py        # 主引擎
│   ├── analyzers/
│   │   ├── style.py         # 风格分析器
│   │   └── privacy.py       # 隐私脱敏引擎
│   ├── generators/
│   │   └── style.py         # 风格生成器
│   ├── importers/
│   │   └── platforms.py     # 平台导入器
│   ├── ui/
│   │   └── dashboard.py     # TUI 仪表盘
│   └── utils/
│       └── helpers.py       # 工具函数
├── tests/
│   └── test_chatclone.py    # 测试套件（40 个测试）
├── data/
│   └── samples/             # 示例数据
├── pyproject.toml
├── LICENSE
└── README.md
```

---

<a id="-开源协议"></a>

## 📄 开源协议

本项目基于 [MIT License](https://github.com/gitstq/ChatClone-CLI/blob/main/LICENSE) 开源。

```
MIT License

Copyright (c) 2025 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

---

<p align="center">
  <b>ChatClone-CLI</b> · 轻量级 AI 聊天风格克隆与分析引擎<br>
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>

---
---

<a id="-繁體中文"></a>

## 🎉 專案介紹

**ChatClone-CLI** 是一款零外部依賴的輕量級命令列工具，專注於從聊天記錄中提取個人寫作風格特徵，並生成模仿該風格的文字。它不僅是一個風格分析器，更是一個理解「你如何說話」的智慧引擎。

### 🔥 解決的核心痛點

| 痛點 | ChatClone-CLI 的方案 |
|------|---------------------|
| 聊天記錄中包含大量**隱私敏感資訊** | 內建**隱私脫敏引擎**，自動識別並遮蔽手機號、信箱、身分證、銀行卡、IP 位址、地址等 |
| 現有工具依賴龐大，安裝複雜 | **純 Python 3.8+**，零外部依賴，`pip install` 即用 |
| 多平台聊天記錄格式不統一 | 支援**微信、Telegram、QQ、WhatsApp、通用格式**五大平台匯入 |
| 風格分析停留在表面 | 深度提取**詞彙豐富度、句式模式、語氣特徵、表情習慣、活躍時段**等 20+ 維度 |
| 缺乏直觀的展示方式 | 內建**彩色 TUI 儀表盤**，終端中即可呈現專業級分析報告 |

### ✨ 差異化亮點

- **🔒 隱私優先**：所有資料處理均在本地完成，隱私脫敏引擎覆蓋 7 大類敏感資訊，從源頭保護用戶隱私
- **🎨 風格指紋**：透過 20+ 維度特徵提取，生成獨一無二的「風格簽名」（Style Signature）
- **📊 雙人對比**：支援兩份聊天記錄的風格對比，量化相似度評分
- **🚀 極致輕量**：整個專案零外部依賴，單檔即可運行，適合嵌入任何 Python 工作流
- **🧪 品質保障**：40 個單元測試全部通過，覆蓋核心功能模組

---

<a id="-核心特性-1"></a>

## ✨ 核心特性

### 🧠 智慧風格分析
從聊天記錄中提取 **20+ 維度**的寫作風格特徵，包括但不限於：
- **詞彙分析**：詞頻統計、詞彙豐富度、高頻詞 Top 30、常用短語
- **句式模式**：平均句長、段落長度、問號/驚嘆號/省略號使用頻率
- **語氣特徵**：正式度評分、情感傾向（-1 到 +1）、幽默指數
- **表達習慣**：問候語、告別語、口頭禪、填充詞
- **社交模式**：連結/提及/標籤使用頻率、中英文混用比例
- **時間規律**：活躍時段分析、訊息頻率分佈

### 🎭 風格克隆生成
基於學習到的風格特徵，生成模仿目標人物寫作風格的文字：
- **語氣自適應**：根據風格檔案自動偵測主導語氣（積極/中性/提問/熱情/沉思）
- **模板驅動**：5 種語氣模板，結合風格特徵動態填充
- **風格變換**：自動應用語氣詞、表情、標點習慣等風格特徵
- **置信度評分**：為每條生成訊息提供風格匹配置信度

### 🛡️ 隱私脫敏引擎
自動識別並遮蔽 **7 大類**敏感資訊：

| 類型 | 遮蔽規則 | 範例 |
|------|---------|------|
| 📱 手機號 | 保留前3後4位 | `138****5678` |
| 📧 信箱 | 保留首尾字元 | `t***t@example.com` |
| 🪪 身分證 | 保留前4後4位 | `1101********1234` |
| 💳 銀行卡 | 保留前4後4位 | `6222********9012` |
| 🌐 IP 位址 | 完全遮蔽 | `***.***.***.xxx` |
| 🏠 地址 | 保留前3字元 | `北京市**********` |
| 🔑 敏感關鍵詞 | 遮蔽後續內容 | `密碼**********` |

### 📥 多平台匯入
支援主流聊天平台的聊天記錄匯入：

| 平台 | 支援格式 | 說明 |
|------|---------|------|
| 💬 微信 | JSON / TXT | 支援微信匯出的 JSON 和 TXT 格式 |
| ✈️ Telegram | JSON | 支援 Telegram 的 `result.json` 匯出 |
| 🐧 QQ | TXT | 支援 QQ 聊天記錄 TXT 匯出 |
| 📱 WhatsApp | TXT | 支援 WhatsApp 的 TXT 匯出格式 |
| 📄 通用 | JSON / CSV / TXT | 自動偵測格式，靈活適配 |

### 🖥️ 彩色 TUI 儀表盤
終端內呈現專業級分析報告，支援：
- **進度條視覺化**：詞彙豐富度、正式度、情感傾向等指標
- **顏色編碼評分**：綠色（高）/ 黃色（中）/ 紅色（低）
- **風格對比面板**：雙人風格對比，直觀展示差異與共性
- **隱私脫敏報告**：展示各類敏感資訊的遮蔽統計

---

<a id="-快速開始-1"></a>

## 🚀 快速開始

### 環境需求

- **Python 3.8+**（無其他依賴）

### 安裝

```bash
# 從 PyPI 安裝（推薦）
pip install chatclone-cli

# 或從原始碼安裝
git clone https://github.com/gitstq/ChatClone-CLI.git
cd ChatClone-CLI
pip install -e .
```

### 一分鐘體驗

```bash
# 執行互動式 Demo（內建範例資料，無需準備檔案）
chatclone demo
```

### 基本使用

```bash
# 分析聊天風格
chatclone analyze chat.json

# 生成模仿風格的文字
chatclone clone chat.json --prompt "今天學了新東西" --count 5

# 對比兩個人的聊天風格
chatclone compare alice_chat.json bob_chat.json

# 生成完整分析報告
chatclone report chat.json

# 從微信匯入聊天記錄
chatclone import wechat --input wechat_export.json --output standardized.json
```

---

<a id="-詳細使用指南-1"></a>

## 📖 詳細使用指南

### 1. `chatclone analyze` — 風格分析

分析聊天記錄中的寫作風格特徵，輸出風格檔案。

```bash
# 基本用法
chatclone analyze <input_file>

# 指定輸出格式（JSON / TXT / CSV）
chatclone analyze chat.json --format json

# 指定輸出檔案路徑
chatclone analyze chat.json --format txt --output analysis_report.txt
```

**輸出內容**：詞彙統計、句式模式、表情使用、語氣分析、社交模式、活躍時段、Top 詞彙排行等完整風格檔案。

### 2. `chatclone clone` — 風格克隆

學習目標人物的寫作風格，生成模仿該風格的文字。

```bash
# 基本用法（預設生成 5 條訊息）
chatclone clone <input_file>

# 指定生成主題
chatclone clone chat.json --prompt "週末去爬山"

# 指定生成數量
chatclone clone chat.json --count 10

# 儲存生成結果
chatclone clone chat.json --prompt "今天學了新東西" --count 5 --output generated.json
```

**輸出內容**：生成的文字訊息、風格匹配置信度、命中的風格模式標籤。

### 3. `chatclone compare` — 風格對比

對比兩份聊天記錄的寫作風格差異。

```bash
# 對比兩個聊天記錄檔案
chatclone compare alice_chat.json bob_chat.json
```

**輸出內容**：相似度評分（0-1）、關鍵差異指標、共同風格特徵。評分解讀：
- `>= 0.8`：高度相似，可能為同一人或風格極為接近
- `>= 0.6`：較為相似，存在部分共同寫作習慣
- `>= 0.4`：中等相似，風格有一定重疊
- `< 0.4`：差異顯著，寫作風格截然不同

### 4. `chatclone import` — 平台匯入

將各平台匯出的聊天記錄轉換為統一的 JSON 格式，並自動進行隱私脫敏。

```bash
# 從微信匯入
chatclone import wechat --input wechat_data.json --output chat_standardized.json

# 從 Telegram 匯入
chatclone import telegram --input result.json --output telegram_chat.json

# 從 QQ 匯入
chatclone import qq --input qq_chat.txt --output qq_chat.json

# 從 WhatsApp 匯入
chatclone import whatsapp --input whatsapp.txt --output whatsapp_chat.json

# 通用格式匯入（自動偵測 JSON/CSV/TXT）
chatclone import generic --input raw_chat.txt --output generic_chat.json
```

**輸入檔案格式說明**：

微信 JSON 格式：
```json
[
  {
    "sender": "張三",
    "content": "今天天氣不錯",
    "createTime": 1700000000
  }
]
```

通用 JSON 格式：
```json
[
  {
    "sender": "Alice",
    "content": "Hello!",
    "timestamp": 1700000000
  }
]
```

通用 TXT 格式：
```
[2024-01-01 12:00] Alice: Hello!
[2024-01-01 12:01] Bob: Hi there!
```

### 5. `chatclone report` — 完整報告

生成包含隱私脫敏、風格分析、多人對比的完整分析報告。

```bash
# 生成完整報告
chatclone report chat.json

# 指定輸出路徑
chatclone report chat.json --output full_report.json
```

**報告內容**：隱私脫敏統計 + 所有發言者的風格檔案 + 多人風格交叉對比。

### 6. `chatclone demo` — 互動式演示

使用內建範例資料，展示所有核心功能。

```bash
# 執行互動式 Demo
chatclone demo
```

**演示內容**：範例聊天預覽 → Alice 風格分析 → 風格克隆生成 → Alice vs Bob 風格對比 → 隱私脫敏演示。

---

<a id="-設計思路與迭代規劃-1"></a>

## 💡 設計思路與迭代規劃

### 🎯 設計哲學

1. **隱私即預設**：所有資料處理在本地完成，匯入時自動脫敏，不依賴任何外部服務
2. **零依賴原則**：純 Python 標準庫實現，避免引入第三方依賴帶來的安全和相容性問題
3. **可解釋性**：每個分析維度都有明確的含義和視覺化展示，不做「黑盒」分析
4. **漸進式複雜度**：從 `demo` 一鍵體驗到 `report` 深度分析，滿足不同層次需求

### 🏗️ 技術選型

| 決策點 | 選擇 | 理由 |
|--------|------|------|
| 語言 | Python 3.8+ | 生態豐富、文字處理能力強、跨平台 |
| 依賴管理 | 零外部依賴 | 降低安裝門檻、提升安全性、簡化部署 |
| 分詞策略 | 中文 bigram + 英文空格分詞 | 無需額外分詞庫，兼顧中英文處理 |
| 風格生成 | 模板驅動 + 隨機組合 | 輕量、可控、可解釋，避免引入 LLM 依賴 |
| 終端 UI | ANSI 跳脫碼 | 零依賴實現彩色輸出，相容主流終端 |

### 📅 迭代規劃

- [x] **v1.0.0** — 核心功能：風格分析、風格克隆、隱私脫敏、多平台匯入、TUI 儀表盤、風格對比
- [ ] **v1.1.0** — 增強分析：上下文感知分析、對話角色識別、情感時間序列
- [ ] **v1.2.0** — 匯出增強：HTML/PDF 報告匯出、圖表視覺化
- [ ] **v2.0.0** — 智慧升級：可選 LLM 後端接入、深度風格學習、多語言優化

---

<a id="-安裝與部署指南-1"></a>

## 📦 安裝與部署指南

### 方式一：pip 安裝（推薦）

```bash
pip install chatclone-cli
```

安裝完成後即可在任意終端使用 `chatclone` 命令。

### 方式二：從原始碼安裝

```bash
# 複製倉庫
git clone https://github.com/gitstq/ChatClone-CLI.git
cd ChatClone-CLI

# 安裝（開發模式）
pip install -e .
```

### 方式三：直接運行（無需安裝）

```bash
git clone https://github.com/gitstq/ChatClone-CLI.git
cd ChatClone-CLI
python -m chatclone --help
python -m chatclone demo
```

### 驗證安裝

```bash
# 查看版本
chatclone --version

# 查看說明
chatclone --help

# 執行測試
python -m unittest tests.test_chatclone -v
```

### 系統相容性

| 作業系統 | 支援狀態 |
|---------|---------|
| 🪟 Windows | ✅ 完全支援 |
| 🐧 Linux | ✅ 完全支援 |
| 🍎 macOS | ✅ 完全支援 |

---

<a id="-貢獻指南-1"></a>

## 🤝 貢獻指南

我們歡迎並感謝所有形式的貢獻！無論是提交 Bug、改進文件，還是貢獻新功能。

### 開發環境搭建

```bash
# 1. Fork 並複製倉庫
git clone https://github.com/<your-username>/ChatClone-CLI.git
cd ChatClone-CLI

# 2. 安裝開發模式
pip install -e .

# 3. 執行測試，確保全部通過
python -m unittest tests.test_chatclone -v

# 4. 驗證 CLI 功能
python -m chatclone demo
```

### 貢獻流程

1. **Fork** 本倉庫
2. 建立特性分支：`git checkout -b feat/your-feature`
3. 進行開發並編寫測試
4. 執行測試確保通過：`python -m unittest tests.test_chatclone -v`
5. 提交程式碼（遵循 [Conventional Commits](https://www.conventionalcommits.org/) 規範）
6. 推送到遠端分支：`git push origin feat/your-feature`
7. 提交 Pull Request

### Commit 規範

| 前綴 | 用途 | 範例 |
|------|------|------|
| `feat:` | 新功能 | `feat: add WhatsApp importer` |
| `fix:` | Bug 修復 | `fix: correct Chinese tokenizer` |
| `docs:` | 文件更新 | `docs: update README` |
| `refactor:` | 程式碼重構 | `refactor: simplify parser logic` |
| `test:` | 測試相關 | `test: add privacy sanitizer tests` |
| `chore:` | 建構/工具 | `chore: update pyproject.toml` |

### 專案結構

```
ChatClone-CLI/
├── chatclone/
│   ├── __init__.py          # 封裝初始化
│   ├── __main__.py          # CLI 入口
│   ├── core/
│   │   ├── models.py        # 資料模型
│   │   ├── parser.py        # 聊天記錄解析器
│   │   └── engine.py        # 主引擎
│   ├── analyzers/
│   │   ├── style.py         # 風格分析器
│   │   └── privacy.py       # 隱私脫敏引擎
│   ├── generators/
│   │   └── style.py         # 風格生成器
│   ├── importers/
│   │   └── platforms.py     # 平台匯入器
│   ├── ui/
│   │   └── dashboard.py     # TUI 儀表盤
│   └── utils/
│       └── helpers.py       # 工具函式
├── tests/
│   └── test_chatclone.py    # 測試套件（40 個測試）
├── data/
│   └── samples/             # 範例資料
├── pyproject.toml
├── LICENSE
└── README.md
```

---

<a id="-開源協議-1"></a>

## 📄 開源協議

本專案基於 [MIT License](https://github.com/gitstq/ChatClone-CLI/blob/main/LICENSE) 開源。

```
MIT License

Copyright (c) 2025 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

---

<p align="center">
  <b>ChatClone-CLI</b> · 輕量級 AI 聊天風格克隆與分析引擎<br>
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>

---
---

<a id="-english"></a>

## 🎉 Project Introduction

**ChatClone-CLI** is a zero-dependency lightweight command-line tool that extracts personal writing style features from chat history and generates text that mimics that style. It's not just a style analyzer -- it's an intelligent engine that understands *how you speak*.

### 🔥 Core Pain Points Solved

| Pain Point | ChatClone-CLI Solution |
|------------|----------------------|
| Chat records contain **privacy-sensitive information** | Built-in **privacy sanitizer** that auto-detects and masks phone numbers, emails, ID cards, bank cards, IP addresses, and addresses |
| Existing tools are bloated with complex installations | **Pure Python 3.8+**, zero external dependencies, ready with `pip install` |
| Inconsistent chat record formats across platforms | Supports **WeChat, Telegram, QQ, WhatsApp, and Generic** -- 5 major platform imports |
| Style analysis remains superficial | Deep extraction of **20+ dimensions**: vocabulary richness, sentence patterns, tone characteristics, emoji habits, active hours, and more |
| Lack of intuitive visualization | Built-in **colorful TUI dashboard** for professional-grade analysis reports right in your terminal |

### ✨ Differentiation Highlights

- **🔒 Privacy-First**: All data processing happens locally. The privacy sanitizer covers 7 categories of sensitive information, protecting user privacy from the source
- **🎨 Style Fingerprint**: Generates a unique "Style Signature" through 20+ dimensional feature extraction
- **📊 Dual Comparison**: Supports style comparison between two chat histories with quantified similarity scoring
- **🚀 Ultra-Lightweight**: Zero external dependencies across the entire project. Runs from a single file. Perfect for embedding in any Python workflow
- **🧪 Quality Assured**: 40 unit tests, all passing, covering core functional modules

---

<a id="-core-features"></a>

## ✨ Core Features

### 🧠 Intelligent Style Analysis
Extracts **20+ dimensions** of writing style features from chat records, including:
- **Vocabulary Analysis**: Word frequency, vocabulary richness, Top 30 high-frequency words, common phrases
- **Sentence Patterns**: Average sentence length, paragraph length, question mark / exclamation mark / ellipsis usage frequency
- **Tone Characteristics**: Formality score, sentiment tendency (-1 to +1), humor index
- **Expression Habits**: Greeting words, farewell words, catchphrases, filler words
- **Social Patterns**: Link / mention / hashtag usage frequency, Chinese-English language mix ratio
- **Time Patterns**: Active hours analysis, message frequency distribution

### 🎭 Style Cloning Generation
Generates text that mimics a target person's writing style based on learned features:
- **Tone Adaptation**: Automatically detects the dominant tone (positive / neutral / inquisitive / enthusiastic / thoughtful) from the style profile
- **Template-Driven**: 5 tone templates dynamically filled with style features
- **Style Transformations**: Automatically applies tone particles, emojis, punctuation habits, and other style features
- **Confidence Scoring**: Provides a style match confidence score for each generated message

### 🛡️ Privacy Sanitizer
Automatically detects and masks **7 categories** of sensitive information:

| Type | Masking Rule | Example |
|------|-------------|---------|
| 📱 Phone Number | Keep first 3 and last 4 digits | `138****5678` |
| 📧 Email | Keep first and last characters | `t***t@example.com` |
| 🪪 ID Card | Keep first 4 and last 4 digits | `1101********1234` |
| 💳 Bank Card | Keep first 4 and last 4 digits | `6222********9012` |
| 🌐 IP Address | Fully masked | `***.***.***.xxx` |
| 🏠 Address | Keep first 3 characters | `北京市**********` |
| 🔑 Sensitive Keywords | Mask subsequent content | `密码**********` |

### 📥 Multi-Platform Import
Supports chat history imports from major platforms:

| Platform | Supported Formats | Notes |
|----------|-------------------|-------|
| 💬 WeChat | JSON / TXT | Supports WeChat exported JSON and TXT formats |
| ✈️ Telegram | JSON | Supports Telegram `result.json` export |
| 🐧 QQ | TXT | Supports QQ chat history TXT export |
| 📱 WhatsApp | TXT | Supports WhatsApp TXT export format |
| 📄 Generic | JSON / CSV / TXT | Auto-detects format, flexibly adaptable |

### 🖥️ Colorful TUI Dashboard
Professional-grade analysis reports right in your terminal:
- **Progress Bar Visualization**: Vocabulary richness, formality, sentiment tendency, and more
- **Color-Coded Scoring**: Green (high) / Yellow (medium) / Red (low)
- **Style Comparison Panel**: Dual-person style comparison, intuitively showing differences and commonalities
- **Privacy Sanitization Report**: Displays masking statistics for each category of sensitive information

---

<a id="-quick-start"></a>

## 🚀 Quick Start

### Requirements

- **Python 3.8+** (no other dependencies)

### Installation

```bash
# Install from PyPI (recommended)
pip install chatclone-cli

# Or install from source
git clone https://github.com/gitstq/ChatClone-CLI.git
cd ChatClone-CLI
pip install -e .
```

### One-Minute Tryout

```bash
# Run the interactive demo (built-in sample data, no files needed)
chatclone demo
```

### Basic Usage

```bash
# Analyze chat style
chatclone analyze chat.json

# Generate text in a cloned style
chatclone clone chat.json --prompt "Learned something new today" --count 5

# Compare two people's chat styles
chatclone compare alice_chat.json bob_chat.json

# Generate a full analysis report
chatclone report chat.json

# Import chat history from WeChat
chatclone import wechat --input wechat_export.json --output standardized.json
```

---

<a id="-detailed-usage-guide"></a>

## 📖 Detailed Usage Guide

### 1. `chatclone analyze` — Style Analysis

Analyze writing style features from chat history and output a style profile.

```bash
# Basic usage
chatclone analyze <input_file>

# Specify output format (JSON / TXT / CSV)
chatclone analyze chat.json --format json

# Specify output file path
chatclone analyze chat.json --format txt --output analysis_report.txt
```

**Output**: Vocabulary statistics, sentence patterns, emoji usage, tone analysis, social patterns, active hours, Top vocabulary ranking, and a complete style profile.

### 2. `chatclone clone` — Style Cloning

Learn a target person's writing style and generate text that mimics it.

```bash
# Basic usage (generates 5 messages by default)
chatclone clone <input_file>

# Specify a topic for generation
chatclone clone chat.json --prompt "Going hiking this weekend"

# Specify the number of messages to generate
chatclone clone chat.json --count 10

# Save generated results
chatclone clone chat.json --prompt "Learned something new today" --count 5 --output generated.json
```

**Output**: Generated text messages, style match confidence, and matched style pattern tags.

### 3. `chatclone compare` — Style Comparison

Compare writing style differences between two chat histories.

```bash
# Compare two chat history files
chatclone compare alice_chat.json bob_chat.json
```

**Output**: Similarity score (0-1), key difference metrics, and common style traits. Score interpretation:
- `>= 0.8`: Very similar -- likely the same person or very close style
- `>= 0.6`: Similar -- some shared writing habits
- `>= 0.4`: Moderate -- some overlap in style
- `< 0.4`: Different -- distinct writing styles

### 4. `chatclone import` — Platform Import

Convert platform-exported chat records to a unified JSON format with automatic privacy sanitization.

```bash
# Import from WeChat
chatclone import wechat --input wechat_data.json --output chat_standardized.json

# Import from Telegram
chatclone import telegram --input result.json --output telegram_chat.json

# Import from QQ
chatclone import qq --input qq_chat.txt --output qq_chat.json

# Import from WhatsApp
chatclone import whatsapp --input whatsapp.txt --output whatsapp_chat.json

# Generic format import (auto-detects JSON/CSV/TXT)
chatclone import generic --input raw_chat.txt --output generic_chat.json
```

**Input file format examples**:

WeChat JSON format:
```json
[
  {
    "sender": "Zhang San",
    "content": "Nice weather today",
    "createTime": 1700000000
  }
]
```

Generic JSON format:
```json
[
  {
    "sender": "Alice",
    "content": "Hello!",
    "timestamp": 1700000000
  }
]
```

Generic TXT format:
```
[2024-01-01 12:00] Alice: Hello!
[2024-01-01 12:01] Bob: Hi there!
```

### 5. `chatclone report` — Full Report

Generate a comprehensive analysis report with privacy sanitization, style analysis, and multi-person comparison.

```bash
# Generate a full report
chatclone report chat.json

# Specify output path
chatclone report chat.json --output full_report.json
```

**Report contents**: Privacy sanitization statistics + style profiles for all senders + cross-sender style comparison.

### 6. `chatclone demo` — Interactive Demo

Showcases all core features using built-in sample data.

```bash
# Run the interactive demo
chatclone demo
```

**Demo contents**: Sample chat preview → Alice style analysis → Style cloning generation → Alice vs Bob style comparison → Privacy sanitization demo.

---

<a id="-design-philosophy--roadmap"></a>

## 💡 Design Philosophy & Roadmap

### 🎯 Design Philosophy

1. **Privacy by Default**: All data processing happens locally. Imports are automatically sanitized. No external services are relied upon
2. **Zero-Dependency Principle**: Implemented with pure Python standard library, avoiding security and compatibility issues from third-party dependencies
3. **Explainability**: Every analysis dimension has clear meaning and visual presentation -- no "black box" analysis
4. **Progressive Complexity**: From one-click `demo` experience to deep `report` analysis, satisfying different levels of needs

### 🏗️ Technical Choices

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Language | Python 3.8+ | Rich ecosystem, strong text processing, cross-platform |
| Dependency Management | Zero external dependencies | Lower installation barrier, better security, simpler deployment |
| Tokenization | Chinese bigram + English whitespace | No extra tokenization library needed, handles both Chinese and English |
| Style Generation | Template-driven + random combination | Lightweight, controllable, explainable, avoids LLM dependency |
| Terminal UI | ANSI escape codes | Zero-dependency colored output, compatible with mainstream terminals |

### 📅 Roadmap

- [x] **v1.0.0** — Core features: Style analysis, style cloning, privacy sanitization, multi-platform import, TUI dashboard, style comparison
- [ ] **v1.1.0** — Enhanced analysis: Context-aware analysis, dialogue role identification, sentiment time series
- [ ] **v1.2.0** — Export enhancements: HTML/PDF report export, chart visualization
- [ ] **v2.0.0** — Intelligence upgrade: Optional LLM backend integration, deep style learning, multilingual optimization

---

<a id="-installation--deployment"></a>

## 📦 Installation & Deployment Guide

### Option 1: pip install (Recommended)

```bash
pip install chatclone-cli
```

After installation, the `chatclone` command is available in any terminal.

### Option 2: Install from Source

```bash
# Clone the repository
git clone https://github.com/gitstq/ChatClone-CLI.git
cd ChatClone-CLI

# Install in development mode
pip install -e .
```

### Option 3: Run Directly (No Installation)

```bash
git clone https://github.com/gitstq/ChatClone-CLI.git
cd ChatClone-CLI
python -m chatclone --help
python -m chatclone demo
```

### Verify Installation

```bash
# Check version
chatclone --version

# View help
chatclone --help

# Run tests
python -m unittest tests.test_chatclone -v
```

### System Compatibility

| Operating System | Support Status |
|-----------------|----------------|
| 🪟 Windows | ✅ Fully supported |
| 🐧 Linux | ✅ Fully supported |
| 🍎 macOS | ✅ Fully supported |

---

<a id="-contributing"></a>

## 🤝 Contributing Guide

We welcome and appreciate all forms of contribution! Whether it's filing a bug, improving documentation, or contributing new features.

### Development Setup

```bash
# 1. Fork and clone the repository
git clone https://github.com/<your-username>/ChatClone-CLI.git
cd ChatClone-CLI

# 2. Install in development mode
pip install -e .

# 3. Run tests to ensure they all pass
python -m unittest tests.test_chatclone -v

# 4. Verify CLI functionality
python -m chatclone demo
```

### Contribution Workflow

1. **Fork** this repository
2. Create a feature branch: `git checkout -b feat/your-feature`
3. Make your changes and write tests
4. Run tests to ensure they pass: `python -m unittest tests.test_chatclone -v`
5. Commit your code (following the [Conventional Commits](https://www.conventionalcommits.org/) specification)
6. Push to your remote branch: `git push origin feat/your-feature`
7. Submit a Pull Request

### Commit Convention

| Prefix | Purpose | Example |
|--------|---------|---------|
| `feat:` | New features | `feat: add WhatsApp importer` |
| `fix:` | Bug fixes | `fix: correct Chinese tokenizer` |
| `docs:` | Documentation updates | `docs: update README` |
| `refactor:` | Code refactoring | `refactor: simplify parser logic` |
| `test:` | Test-related | `test: add privacy sanitizer tests` |
| `chore:` | Build/tools | `chore: update pyproject.toml` |

### Project Structure

```
ChatClone-CLI/
├── chatclone/
│   ├── __init__.py          # Package init
│   ├── __main__.py          # CLI entry point
│   ├── core/
│   │   ├── models.py        # Data models
│   │   ├── parser.py        # Chat history parser
│   │   └── engine.py        # Main engine
│   ├── analyzers/
│   │   ├── style.py         # Style analyzer
│   │   └── privacy.py       # Privacy sanitizer
│   ├── generators/
│   │   └── style.py         # Style generator
│   ├── importers/
│   │   └── platforms.py     # Platform importers
│   ├── ui/
│   │   └── dashboard.py     # TUI dashboard
│   └── utils/
│       └── helpers.py       # Utility functions
├── tests/
│   └── test_chatclone.py    # Test suite (40 tests)
├── data/
│   └── samples/             # Sample data
├── pyproject.toml
├── LICENSE
└── README.md
```

---

<a id="-license"></a>

## 📄 License

This project is open-sourced under the [MIT License](https://github.com/gitstq/ChatClone-CLI/blob/main/LICENSE).

```
MIT License

Copyright (c) 2025 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

---

<p align="center">
  <b>ChatClone-CLI</b> · Lightweight AI Chat Style Cloning & Analysis Engine<br>
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>
