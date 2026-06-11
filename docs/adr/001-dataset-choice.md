# ADR 001: 数据集选择

**状态**: 已通过  
**日期**: 2026-06-11

## 背景

项目需要在Roboflow上选择建筑外立面缺陷检测数据集，用于训练YOLOv8n。

## 决策

选择 `yunisss-workspace/facade-condition-intelligence/3`。

## 备选方案

| 数据集 | 图片量 | 类别数 | 放弃原因 |
|---|---|---|---|
| `team5/wall-crack-yccht` | 3637 | 1 | 单类裂缝，文档深度不足 |
| `yunhao/facade-defect-zmo1a` | 645 | 1 | 无预训练baseline，质量不可预判 |
| `1-7frt7/concrete-crack-spalling` | 1390 | 2 | 实例分割，无test split |

## 理由

1. **主题完全对齐**：数据集名称即为"外立面状况智能检测"，与高层建筑外墙检测场景一致
2. **4类缺陷**：Crack/Spalling/Efflorescence/Wire 提供多分类深度，支撑报告技术章节
3. **可改进的baseline**：Roboflow训练模型mAP=49.48，留下明确的优化空间
4. **YOLOv8兼容**：YOLOv11导出格式与ultralytics YOLOv8训练完全兼容

## 后果

- 数据集仅644张原始图片（增强后~3000张），可能影响泛化能力
- 需在训练时开启Mosaic+MixUp增强弥补数据量不足
