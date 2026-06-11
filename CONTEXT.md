# Facade Crack Detection — 术语表

## 领域术语

| 术语 | 英文 | 定义 |
|---|---|---|
| 外立面缺陷检测 | Facade Defect Detection | 使用计算机视觉技术识别建筑外立面（外墙）的缺陷 |
| 裂缝 | Crack | 墙体表面的线性断裂，是最常见的建筑缺陷类型 |
| 剥落 | Spalling | 混凝土表面片状脱落，通常由钢筋锈蚀膨胀引起 |
| 风化 | Efflorescence | 墙体表面白色盐类结晶析出，由水分渗透蒸发形成 |
| 钢筋外露 | Wire (Rebar Exposure) | 保护层剥落后内部钢筋暴露于空气 |

## 技术术语

| 术语 | 定义 |
|---|---|
| YOLOv8n | Ultralytics YOLOv8 Nano，3.2M参数的轻量目标检测模型 |
| mAP50 | IoU=0.5时的平均精度，评估检测框定位准确度 |
| 迁移学习 | 使用COCO预训练权重初始化模型，在裂缝数据集上微调 |
| Mosaic增强 | 将4张训练图片拼接为1张，增加小目标多样性 |
| SGD优化器 | 随机梯度下降+Momentum，小数据集上泛化优于Adam |

## 项目术语

| 术语 | 含义 |
|---|---|
| 本项目/FCD | Facade Crack Detection，本仓库的简称 |
| Roboflow | 数据集托管平台，本项目数据集来源 |
| ultralytics | YOLO模型的官方Python实现，训练和推理框架 |
