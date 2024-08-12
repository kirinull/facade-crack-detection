# 无人机外墙裂缝检测系统

基于 YOLOv8n 的高层建筑外墙裂缝目标检测。

## 项目概述

- **目标**：无人机视角下的外墙裂缝自动检测
- **模型**：YOLOv8n
- **数据来源**：Roboflow API

## 技术栈

YOLOv8n · Roboflow · YAML 数据集配置 · Python

## 核心工作

1. **数据集获取**：通过 Roboflow API 获取裂缝检测标注数据集
2. **模型训练**：YOLOv8n 目标检测训练
3. **方案决策**：对比 AirSim / Gazebo / Simulink 三种仿真方案，确定纯视觉识别路线
4. **推理验证**：完成训练到视频推理全流程

## 目录结构

```
facade_crack_detection/
├── data.yaml           # 数据集配置文件
├── train/              # 训练集
├── valid/              # 验证集
└── runs/               # 训练输出（gitignore）
```

## 技术选型说明

评估了三种仿真方案：
- **AirSim**：计算开销大，部署复杂
- **Gazebo**：与视觉模型集成困难
- **Simulink**：仿真到现实的迁移成本高

最终确定纯视觉识别路线：直接使用真实裂缝图像训练，避免仿真合成引入的分布偏移。

> Last updated: 2026-06-23

