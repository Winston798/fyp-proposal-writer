# FYP Proposal Writer

[![Codex Skill](https://img.shields.io/badge/Codex-Skill%20Framework-4F46E5?style=flat-square&logo=openai&logoColor=white)](SKILL.md)
[![Research Workflow](https://img.shields.io/badge/Workflow-Evidence--Driven-8B5CF6?style=flat-square)](references/gap-verification-protocol.md)
[![Python Auditor](https://img.shields.io/badge/Python-Proposal%20Auditor-3776AB?style=flat-square&logo=python&logoColor=white)](scripts/audit_proposal.py)
[![License: MIT](https://img.shields.io/github/license/Winston798/fyp-proposal-writer?style=flat-square&color=F4B400)](LICENSE)
[![Last Commit](https://img.shields.io/github/last-commit/Winston798/fyp-proposal-writer?style=flat-square&color=2EA44F)](https://github.com/Winston798/fyp-proposal-writer/commits/main)

> 一个 AI 驱动的技能框架，用于指导计算机、软件工程和数据科学专业的毕业设计（FYP）研究提案撰写。

## 项目概述

**FYP Proposal Writer** 是一个结构化的技能框架，旨在充当提案教练、协作者和审稿人。它将 FYP 提案撰写过程从一个令人望而生畏的任务转变为一个系统化、基于证据的工作流程。

无论你处于哪个阶段——从初步想法开始、精炼选题、进行文献综述，还是润色终稿——本技能都能提供：

- **结构化工作流**：覆盖提案开发的每个阶段
- **循证验证协议**：基于 3 篇文献证据规则的研究缺口验证
- **学术严谨性**：在确保本科生可行性的前提下保持学术标准
- **自动化审计工具**：提供机械性检查与自动化支持

## 核心功能

### 主要能力

- **选题构思与聚焦**：利用 MERIT 框架（Manageable, Ethical, Researchable, Interesting, Telling）将宽泛兴趣转化为可研究的问题
- **文献综合**：构建证据矩阵，并通过同行评审来源验证研究缺口
- **提案撰写**：按照标准学术模板，提供逐节指导
- **方法设计**：将研究目标与方法、指标和评估计划对齐
- **质量保证**：结合自动化审计与专家级审查清单

### 内置安全机制

- **反伪造协议**：绝不虚构参考文献、数据集或研究发现
- **3 篇文献证据规则**：每个声称的研究缺口都需要 ≥3 篇同行评审论文的支持
- **缺口验证**：在任何起草工作开始之前进行结构化验证
- **范围现实性**：确保提案在本科生能力范围内可实现

## 仓库结构

```
fyp-proposal-writer/
├── SKILL.md                           # 核心技能定义与工作流
├── agents/
│   └── openai.yaml                    # 智能体配置
├── assets/
│   ├── gap-evidence-template.md       # 研究缺口验证工作表
│   ├── proposal-template.md           # Markdown 提案起草模板
│   └── synthesis-matrix-template.csv  # 文献综合矩阵
├── references/
│   ├── gap-verification-protocol.md   # 缺口验证规则与标准
│   ├── literature-synthesis-and-gap.md # 文献综述方法论
│   ├── methodology-evaluation-design.md # 研究设计指南
│   ├── proposal-section-playbook.md   # 逐节撰写指南
│   └── revision-quality-gates.md    # 审查与修订清单
└── scripts/
    └── audit_proposal.py              # 自动化提案审计工具
```

## 技术栈

| 组件 | 技术 | 用途 |
|-----------|------------|---------|
| 技能框架 | Codex Skills | AI 智能体编排 |
| 智能体配置 | YAML | 大语言模型行为规范 |
| 模板 | Markdown | 人类可读的文档模板 |
| 数据 | CSV | 结构化文献矩阵 |
| 自动化 | Python 3.8+ | 提案审计与验证 |

## 安装指南

### 环境要求

- Python 3.8 或更高版本
- Git

### 安装步骤

1. 克隆仓库：
```bash
git clone https://github.com/Winston798/fyp-proposal-writer.git
cd fyp-proposal-writer
```

2. （可选）创建 Python 虚拟环境：
```bash
python -m venv venv
source venv/bin/activate  # Windows 系统: venv\Scripts\activate
```

3. 技能已准备就绪。将其集成到兼容 Codex 的 AI 智能体框架中即可使用。

## 使用说明

### 快速开始

1. **选题探索**：从粗略想法开始。本技能将使用 MERIT 标准帮助你聚焦主题。

2. **缺口验证**：在撰写前，使用 `assets/gap-evidence-template.md` 收集至少 3 篇论文的证据。

3. **文献综合**：填写 `assets/synthesis-matrix-template.csv` 以系统化组织你的来源。

4. **起草撰写**：遵循 `references/proposal-section-playbook.md` 进行逐节指导。

5. **自动化审计**：运行自动检查工具：
```bash
python scripts/audit_proposal.py your_proposal.md
```

6. **专家审查**：使用 `references/revision-quality-gates.md` 进行最终质量检查。

### 工作流阶段

| 阶段 | 关键文档 | 操作内容 |
|-------|-------------|--------|
| 1. 诊断 | `SKILL.md` §Diagnose | 确定交付物与约束条件 |
| 2. 研究核心 | `references/literature-synthesis-and-gap.md` | 用 3 篇文献证据验证缺口 |
| 3. 确立基础 | `references/gap-verification-protocol.md` | 确认缺口强度 ≥ 6/10 |
| 4. 起草 | `references/proposal-section-playbook.md` | 按漏斗结构逐节撰写 |
| 5. 方法设计 | `references/methodology-evaluation-design.md` | 设计实验与指标 |
| 6. 审计 | `scripts/audit_proposal.py` + `references/revision-quality-gates.md` | 机械检查 + 专家审查 |

## 方法论

本技能遵循**研究优先、循证驱动**的方法：

1. **无证据不起草**：问题陈述和缺口声明都需要经过验证的证据支持
2. **结构化综合**：文献在撰写正文前被组织成矩阵
3. **对齐检查**：每个研究目标都关联到方法、指标和证据来源
4. **迭代完善**：在定稿前设置多个质量关卡

## 参与贡献

我们欢迎各种形式的贡献！请查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解贡献指南。

### 贡献方向

- 为特定领域增加方法论模板
- 增强审计脚本，增加自动引用检查功能
- 为非英语学术环境提供翻译
- 与文献管理工具集成（Zotero、Mendeley 等）

## 开源协议

本项目采用 MIT 许可证 - 详情见 [LICENSE](LICENSE) 文件。

## 致谢

- 为全球计算机和数据科学专业本科生而构建
- 灵感来源于严谨的学术写作教学法与循证研究方法
- 在 FYP 导师和学生的反馈基础上设计而成

---

**免责声明**：本工具为学术写作提供指导与结构。用户有责任确保其作品符合所在机构的学术诚信政策。
