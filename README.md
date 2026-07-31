# MOE Skill Creator

一个用于创建和重构项目级 Agent Skill 仓库的可复用 skill。它采用“主路由 + 多个专家 skill + 共享知识资产”的结构，把复杂方法论整理成可维护、可验证、可持续扩展的 MOE（Mixture of Experts）skill 项目。

## 适用场景

- 一个领域包含多个可独立复用的能力；
- 多个任务需要不同的执行说明和输出契约；
- 多个专家 skill 共享同一批知识、案例或概念；
- 希望用户只面对一个入口，由主 skill 自动选择专家；
- 需要追踪资料来源、授权范围和知识资产。

对于只有单一输入输出、没有共享知识或路由需求的任务，更适合创建普通单 skill。

## 仓库结构

- `SKILL.md`：主工作流与使用约定。
- `references/`：项目架构、manifest schema、资料与许可证策略。
- `scripts/init_moe_project.py`：根据 manifest 初始化 MOE skill 项目。
- `scripts/validate_moe_project.py`：校验生成项目的结构和内容。
- `scripts/test_moe_project.py`：脚手架与校验器的基础测试。
- `evals/evals.json`：典型触发任务。
- `agents/openai.yaml`：Agent 展示配置。

## 使用

把本仓库安装到 Agent skills 目录后，当任务涉及多 skill 项目、方法论知识系统、主路由与专家协作架构，或明确提到 MOE Skill Creator 时使用。

初始化项目前，先按 `references/manifest-schema.md` 创建 manifest：

```bash
python3 scripts/init_moe_project.py \
  --manifest /absolute/path/to/manifest.json \
  --output /absolute/path/to/output-parent
```

生成后执行校验：

```bash
python3 scripts/validate_moe_project.py /absolute/path/to/project
```

## 本地验证

```bash
python3 scripts/test_moe_project.py
python3 -m py_compile scripts/*.py
```

## 说明

公开仓库不等于自动授予复制、修改或再分发许可；本仓库目前未附加开源许可证。
