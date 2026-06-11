# Facade Crack Detection (FCD)

基于 YOLOv8n 的建筑外立面缺陷检测系统，面向无人机巡检场景。

## 概述

高层建筑外墙人工巡检风险高、效率低。本项目训练轻量级 YOLOv8n 模型，实现 4 类外立面缺陷的实时检测：

- **Crack**（裂缝）
- **Spalling**（剥落）
- **Efflorescence**（风化）
- **Wire**（钢筋外露）

## 快速开始

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 下载数据集（已完成）
python download_dataset.py

# 3. 训练模型
python train.py

# 4. 评估模型
python eval.py

# 5. 推理
python detect.py --source test.jpg
python detect.py --source demo.mp4
```

## 项目结构

```
├── train.py              # 训练脚本（YOLOv8n, 200 epochs, SGD）
├── detect.py             # 推理脚本（图片/视频）
├── eval.py               # 评估脚本（测试集指标）
├── download_dataset.py   # Roboflow 数据集下载
├── requirements.txt      # Python 依赖
├── data.yaml             # 数据集配置
├── CONTEXT.md            # 项目术语表
├── docs/adr/             # 架构决策记录
├── weights/              # 训练好的模型权重
├── runs/                 # 训练/推理/评估输出
├── train/                # 训练集（451张）
├── valid/                # 验证集（129张）
└── test/                 # 测试集（64张）
```

## 技术栈

- **模型**: YOLOv8n (3.2M params)
- **框架**: ultralytics
- **数据集**: Roboflow `facade-condition-intelligence/3`
- **训练**: COCO预训练 + SGD + 余弦退火
- **硬件**: NVIDIA RTX 4080S (16GB)

## 训练参数

| 参数 | 值 |
|---|---|
| Epochs | 200 |
| Batch Size | 64 |
| Optimizer | SGD (lr=0.001) |
| Image Size | 640×640 |
| Mosaic | 前190 epochs |
| MixUp | 0.1 |

## 许可

本项目代码 MIT 许可。数据集使用 CC BY 4.0 许可。
