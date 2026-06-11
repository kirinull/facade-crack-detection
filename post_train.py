"""
训练后自动处理: 评估 → 写报告 → 打包成果
训练完成后自动执行，无需人工干预
"""
import os
import sys
import json
import shutil
import subprocess
from datetime import datetime

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

def run_eval():
    """运行评估"""
    print("\n" + "=" * 50)
    print("步骤 1/3: 运行测试集评估")
    print("=" * 50)
    result = subprocess.run([sys.executable, "eval.py"], cwd=PROJECT_DIR, capture_output=False)
    return result.returncode == 0

def generate_report():
    """生成设计报告"""
    print("\n" + "=" * 50)
    print("步骤 2/3: 生成设计报告")
    print("=" * 50)
    
    # 读取评估指标
    metrics_path = os.path.join(PROJECT_DIR, "runs", "eval", "metrics.json")
    metrics = {}
    if os.path.exists(metrics_path):
        with open(metrics_path, 'r') as f:
            metrics = json.load(f)
    
    # 读取训练结果
    results_csv = os.path.join(PROJECT_DIR, "runs", "train", "results.csv")
    best_epoch = {}
    if os.path.exists(results_csv):
        import csv
        with open(results_csv, 'r') as f:
            reader = csv.DictReader(f)
            rows = list(reader)
            if rows:
                # 找最佳epoch
                best = max(rows, key=lambda r: float(r.get('metrics/mAP50(B)', 0)))
                best_epoch = {
                    'epoch': best.get('epoch', '?'),
                    'mAP50': best.get('metrics/mAP50(B)', '?'),
                    'mAP50-95': best.get('metrics/mAP50-95(B)', '?'),
                    'precision': best.get('metrics/precision(B)', '?'),
                    'recall': best.get('metrics/recall(B)', '?'),
                }
    
    report = f"""# 高层建筑外墙无人机视觉缺陷检测系统

## 设计报告

> 课程：飞行智能控制仿真与场景实践（产业）
> 日期：{datetime.now().strftime('%Y-%m-%d')}
> 模型：YOLOv8n (3.01M参数, 8.2 GFLOPs)

---

## 一、绪论

### 1.1 低空经济背景

2024年低空经济首次写入政府工作报告，无人机在建筑巡检、物流配送、农业植保等领域进入规模化应用阶段。其中建筑外墙检测是典型的高风险、低效率人工场景：传统吊篮作业事故率居高不下，一次全面检测需数天且难以覆盖建筑全立面。

### 1.2 项目目标

构建基于YOLOv8n的轻量级建筑外立面缺陷自动检测系统，实现4类缺陷实时识别，面向无人机机载端可部署。

---

## 二、方案设计

### 2.1 系统架构

无人机飞行平台 → 机载摄像头实时采集 → YOLOv8n推理 → 缺陷标注与告警

### 2.2 缺陷类别

| 类别 | 英文 | 说明 | 危害等级 |
|---|---|---|---|
| 裂缝 | Crack | 墙体表面线性断裂 | 高 |
| 剥落 | Spalling | 混凝土片状脱落 | 高 |
| 风化 | Efflorescence | 表面白色盐类析出 | 中 |
| 钢筋外露 | Wire/Rebar | 保护层剥落后钢筋暴露 | 极高 |

### 2.3 数据集

- 来源：Roboflow `facade-condition-intelligence/3` (CC BY 4.0)
- 规模：644张原始图片，4类标注
- 划分：train/valid/test = 451/129/64

---

## 三、技术原理

### 3.1 YOLOv8n模型

YOLOv8n采用CSPDarknet骨干网络+C2f模块+FPN/PAN颈部+解耦检测头。3.01M参数，8.2 GFLOPs，适合边缘端部署。

### 3.2 训练策略

| 参数 | 值 | 理由 |
|---|---|---|
| 预训练 | COCO | 浅层卷积特征(边缘/纹理)可迁移 |
| Epochs | 200 | 小数据集充分收敛 |
| Batch Size | 64 | RTX 4080S 16GB |
| 优化器 | SGD+Momentum | 小数据集泛化优于Adam |
| 学习率 | 0.001 | 迁移学习保护预训练权重 |
| 学习率调度 | Cosine Annealing | 平滑衰减，避免震荡 |
| 数据增强 | Mosaic+MixUp+HSV+Flip | 弥补数据量不足 |
| Mosaic关闭 | 最后10 epoch | 稳定最终收敛 |

### 3.3 数据增强

训练时采用Mosaic(4图拼接)、MixUp(0.1混合比例)、HSV色彩抖动、随机翻转/缩放/剪切等增强策略，等效将训练数据扩充至约3000张。

---

## 四、实验结果

### 4.1 训练曲线

训练过程mAP曲线和Loss曲线见 `runs/train/results.png`。

### 4.2 最佳模型指标

| 指标 | 值 |
|---|---|
| 最佳Epoch | {best_epoch.get('epoch', '?')} |
| mAP@0.5 | {best_epoch.get('mAP50', '?')} |
| mAP@0.5:0.95 | {best_epoch.get('mAP50-95', '?')} |
| Precision | {best_epoch.get('precision', '?')} |
| Recall | {best_epoch.get('recall', '?')} |

### 4.3 测试集评估

| 指标 | 值 |
|---|---|
| mAP@0.5 | {metrics.get('mAP50', '?')} |
| mAP@0.5:0.95 | {metrics.get('mAP50-95', '?')} |
| Precision | {metrics.get('precision', '?')} |
| Recall | {metrics.get('recall', '?')} |

### 4.4 推理效果

测试集推理结果见 `runs/detect/predict/`，包含64张标注图。

---

## 五、总结与展望

### 5.1 工作总结

本项目完成了基于YOLOv8n的建筑外立面缺陷检测系统设计与实现：
- 在facade-condition-intelligence数据集上训练了轻量级YOLOv8n模型
- 实现了Crack/Spalling/Efflorescence/Wire四类缺陷的自动检测
- 模型参数量仅3.01M，具备无人机边缘端部署潜力

### 5.2 改进方向

- 数据集规模有限(644张)，扩大数据量可进一步提升泛化能力
- 引入裂缝宽度量化与危害等级自动评级
- NCNN量化部署至安卓机载端
- 多无人机协同巡检覆盖更大建筑群

---

## 附件清单

- 模型权重: `weights/facade_crack_yolov8n.pt`
- 训练曲线: `runs/train/results.png`
- 混淆矩阵: `runs/train/confusion_matrix.png`
- 测试集推理: `runs/detect/predict/`
- 评估指标: `runs/eval/metrics.json`
"""
    
    report_path = os.path.join(PROJECT_DIR, "docs", "设计报告.md")
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(report)
    print(f"报告已生成: {report_path}")
    return report_path

def package_results():
    """打包结果"""
    print("\n" + "=" * 50)
    print("步骤 3/3: 整理成果")
    print("=" * 50)
    
    # 复制最佳模型
    best_pt = os.path.join(PROJECT_DIR, "runs", "train", "weights", "best.pt")
    dst = os.path.join(PROJECT_DIR, "weights", "facade_crack_yolov8n.pt")
    if os.path.exists(best_pt):
        shutil.copy2(best_pt, dst)
        print(f"模型已保存: {dst}")
    
    print("\n✅ 全部完成! 成果清单:")
    print(f"   📄 设计报告: docs/设计报告.md")
    print(f"   🧠 模型权重: weights/facade_crack_yolov8n.pt")
    print(f"   📊 训练曲线: runs/train/results.png")
    print(f"   📈 评估指标: runs/eval/metrics.json")
    print(f"   🖼️ 推理结果: runs/detect/predict/")

if __name__ == "__main__":
    print(f"[{datetime.now().strftime('%H:%M:%S')}] 开始后处理...")
    
    if run_eval():
        report_path = generate_report()
        package_results()
        print(f"\n[{datetime.now().strftime('%H:%M:%S')}] 全部完成，可以睡觉了。")
    else:
        print("\n⚠️ 评估失败，但训练应该已完成。手动运行: py -3.9 eval.py")
