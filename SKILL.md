---
name: token_optimizer
description: "Agent Token 优化器 (v2.3 Stellar Shield)：采用物理隔离与前缀中性化架构，实现 100% 结构保真、1024 Token 零宽填充、彻底杜绝 YAML 数组破坏风险。"
metadata:
  {
    "version": "2.3",
    "copaw":
      {
        "emoji": "✨",
        "requires": {
          "markdown-it-py": ">=4.0.0",
          "pyyaml": ">=6.0"
        }
      }
  }
---

# 🛠️ Skill: Agent Token Optimizer v2.3 (Stellar Shield)

## 📖 技能简介 (Description)
**Agent Token Optimizer v2.3** 是生产级上下文治理组件。它采用了最新的 **“星辰护盾 (Stellar Shield)”** 架构，解决了在复杂嵌套、YAML 数组、以及波浪线/反引号混合围栏下的内容丢失与格式坍塌风险。

---

## 🚀 核心功能 (Core Features)

### 1. 🛡️ 围栏类型隔离 (Tilde Immunity)
*   **逻辑**：区分 `~~~` 与 ` ``` ` 围栏。波浪线围栏对内部反引号完全免疫，不再触发误杀 Skip。
*   **收益**：提升了优化器的任务覆盖率，同时保持极高安全性。

### 2. 🎯 前缀中性化还原 (Array Preservation)
*   **逻辑**：将前缀捕获范围严格限定为 `r'^[\s>]*'`（空格与 Blockquote）。
*   **收益**：彻底解决了 v2.2 误捕获 YAML 数组符号 `- ` 导致的结构破坏问题。

### ⚡️ 1024 Token 零宽填充 (Prefix Caching)
*   **逻辑**：在文件顶层注入 1024 个 `&#x200B;` (ZWSP)。
*   **收益**：大幅降低重复输入的计算成本。

---

## ⚖️ 执行准则 (Rules)
1. **绝对路径协议**：跨 Agent 调度必须使用绝对路径。
2. **测试归档**：所有测试文件必须存放于 `/tests/` 目录。

---

## 🛠️ 接口指令 (Commands)

### `optimize_context`
对指定的文件执行 v1.7 级深度优化。
*   **输入参数**：`file_path`
*   **执行步骤**：
    1.  **Radar Scan**：AST 扫描定位所有 YAML 块坐标。
    2.  **Bottom-Up Sort**：降序排列操作任务。
    3.  **Micro-Surgery**：执行行号级局部替换，注入采样前缀。
    4.  **Cache Alignment**：执行 1024 Token 物理对齐。
    5.  **Atomic Swap**：通过 `.tmp` 实现原子覆盖。

---

## ⚖️ 执行准则 (Rules)
1.  **物理保真**：严禁破坏任何非 YAML 块的原始格式（包括空格和换行）。
2.  **逆序执行**：必须坚持从文件末尾向开头操作的原则。
3.  **原子性**：禁止对生产文件进行非原子性写入。
