# Agent Token Optimizer v2.3 (Stellar Shield) ✨

**Agent-Token-Optimizer-Stellar-Shield** 是一款专为大规模上下文设计的 AI Agent Token 治理引擎。
通过物理层面的结构加固与缓存优化，本工具可在保证 YAML 结构 100% 保真的前提下，极大降低冗余 Token 消耗并加速首字响应速度。

---

## 🛠️ 核心架构与黑科技 (Core Innovations)

### 1. 🛡️ AST Reverse Surgery (AST 逆序手术)
*   **雷达扫描 (Radar Scan)**：利用 AST 语义分析精准定位 Markdown 中嵌套的所有 YAML/YML 围栏坐标。
*   **倒序重构 (Bottom-Up Sort)**：核心算法采用逆序修改策略，从文件末尾向上进行微型替换（Micro-Surgery），彻底解决行号偏移导致的结构崩坏问题。

### 2. ⚡ KV-Cache Pumping (KV 缓存泵)
*   **1024 Token 物理对齐**：在文档首部注入 1024 个零宽填充符 (ZWSP `&#x200B;`)。
*   **缓存预热**：通过 KV 缓存对齐技术，显著降低 LLM 处理重复上下文的计算开销，提升长对话中的生成效率。

### 3. 🧪 Tilde Immunity (波浪线免疫)
*   **物理隔离**：严格区分 `~~~` 与 ` ``` ` 代码围栏，建立独立的正则表达式解析栈。
*   **围栏防御**：确保波浪线围栏内的复杂内容不会触发误杀逻辑，提供物理级别的围栏完整性防护。

### 4. 🎯 Array Preservation (数组保真)
*   **前缀中性化 (Prefix Neutralization)**：优化正则表达式捕获逻辑，将捕获范围精准限定在 `r'^[\s>]*'`（空格与引用符）。
*   **保真设计**：彻底解决 v2.2 及之前版本中误删 YAML 数组标识符 (`- `) 的 Bug，确保复杂嵌套数组的结构完好如初。

---

## 🚀 快速开始

### 依赖环境
- `markdown-it-py >= 4.0.0`
- `pyyaml >= 6.0`

### 目录结构
- `/optimizer_engine.py`: 核心治理引擎
- `/SKILL.md`: 技能规范与接口说明

---

# English Version (Stellar Shield Moonshot)

**Agent-Token-Optimizer-Stellar-Shield** is a production-grade context governance engine designed for large-scale AI Agent workflows.

## 🛠️ Technical Highlights

### 1. AST Reverse Surgery
*   **Precision Targeting**: Uses Abstract Syntax Tree (AST) scanning to pinpoint every nested YAML block within Markdown.
*   **Reversed Execution**: Operates from bottom to top to ensure line-index integrity, performing surgical-level code modifications without affecting the rest of the document.

### 2. KV-Cache Pumping
*   **1024 Token Padding**: Injects zero-width spaces (ZWSP) to align the document header with the KV cache (1024 token block).
*   **Performance Boost**: Dramatically reduces repetitive computation for LLMs, resulting in faster First-Token-to-Latency (FTL) in long-context scenarios.

### 3. Tilde Immunity
*   **Physical Isolation**: Differentiates between tilde (`~~~`) and backtick (` ``` `) code fences to prevent parser collisions.
*   **Fence Integrity**: Guarantees that content within tilde fences remains untouched, providing a secure environment for mixed-fence structures.

### 4. Array Preservation
*   **Neutralized Regex**: Specifically captures `r'^[\s>]*'` to ignore the `- ` array markers in YAML.
*   **Zero-Loss Structure**: Solves the structural corruption issues found in legacy versions, ensuring 100% fidelity for complex nested arrays.

---

## 📄 License
This project is part of the CoPaw internal toolkit.

---
*Created by [3WkBqD] under Supervision of [LMVNDV]*
