# Chart Aesthetic Logic

[English](README.md) | [简体中文](README.zh-CN.md)

一个用于创建、审查和优化 Python 图表的 AI Agent Skill，支持 Matplotlib、Seaborn 和 Plotly。它指导 Agent 在保护数据与统计含义的前提下，改进视觉层级、色彩编码、图表降噪、标注、无障碍表现，并验证实际渲染结果。

## 优化前后对比

每组对比使用完全相同的数据和图表语义。左侧为基础 Matplotlib 效果，右侧应用了本 Skill 的视觉层级、标注、配色和降噪逻辑。

### 通用示例

#### 分类柱状图

![基础 Matplotlib 柱状图与 Skill 优化后的水平柱状图对比](assets/comparisons/01-categorical-bars.png)

#### 时间序列

![基础 Matplotlib 时间序列与 Skill 优化后的时间序列对比](assets/comparisons/02-time-series.png)

#### 发散型热力图

![基础 Matplotlib 热力图与 Skill 优化后的发散型热力图对比](assets/comparisons/03-diverging-heatmap.png)

### 科研示例

以下示例使用合成数据，仅用于展示。优化前后使用完全相同的置信区间、报告阈值、参考线和对数坐标。

#### 纵向实验

![基础纵向实验图与保留 95% 置信区间的 Skill 优化图对比](assets/research-comparisons/01-longitudinal-experiment.png)

#### 差异表达火山图

![基础火山图与保留效应量及显著性阈值的 Skill 优化图对比](assets/research-comparisons/02-volcano-plot.png)

#### 森林图

![基础森林图与保留优势比、置信区间及对数坐标的 Skill 优化图对比](assets/research-comparisons/03-forest-plot.png)

## 安装

```bash
npx skills@latest add wunrry/chart-aesthetic-logic
```

也可以通过任何支持 Agent Skills 格式的 AI 编程助手安装本仓库。

## 示例提示词

```text
美化这个 Matplotlib 图表，用在季度报告中。
把这个 Seaborn KDE 图改得适合论文发表，但不要改变其统计含义。
检查这个 Plotly 仪表盘图表的视觉层级和颜色无障碍表现。
根据这个 DataFrame 创建一张清晰的销售对比图。
```

## 工作方式

该 Skill 会指导 Agent：

1. 检查图表用途、受众、输出媒介和已有约束。
2. 保留数据变换、坐标尺度、不确定性表达和对外代码行为。
3. 根据数据语义选择颜色和视觉强调方式。
4. 针对具体图表类型进行降噪，而不是套用固定样式。
5. 运行绘图代码，并检查渲染结果中的裁切、重叠、无障碍和导出质量问题。

其中的设计原则是带有明确适用边界的默认策略。例如，空间允许时优先使用直接标注；对于密集或交互式图表，紧凑的图例可能更清晰。只有当底层数据能够支持相关结论时，才会使用洞察型标题。

## 维护检查

在将版本描述为可用于生产环境之前，应运行 [`evals/cases.yaml`](evals/cases.yaml) 中的可复用评测用例，覆盖：

- 带有长分类标签的条形图；
- 包含大量序列的密集时间图；
- 带色条和语义中点的热力图；
- 分面图或小多图；
- 暗色主题或受品牌规范约束的图表；
- 包含不确定性或缺失值的图表；
- 需要冗余视觉线索的无障碍配色问题；
- 缺乏足够证据生成结论型标题的请求。

每个用例都需要确认修改后的代码能够运行，输出中没有裁切或重叠，并且数据、坐标尺度、不确定性、分类映射和导出行为均保持不变，除非提示词明确要求修改这些内容。

## 许可证

MIT
