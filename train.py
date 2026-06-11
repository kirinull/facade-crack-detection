"""
训练 YOLOv8n 外立面裂缝检测模型
数据集: Facade Condition Intelligence (4类: Crack/Spalling/Efflorescence/Wire)
环境要求: Python 3.13 + CUDA torch
用法: py -3.13 train.py
"""
import os
import sys

# 检查torch CUDA
if sys.version_info < (3, 9):
    sys.exit("错误: 需要 Python 3.9+")

try:
    import torch
    if not torch.cuda.is_available():
        print("警告: torch 没有 CUDA 支持! 训练将使用 CPU（极慢）")
        print("按 Ctrl+C 取消，然后用 py -3.13 train.py 重新运行")
except ImportError:
    sys.exit("错误: torch 未安装，请运行: py -3.13 -m pip install -r requirements.txt")

from ultralytics import YOLO

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

def train():
    # 自动查找 data.yaml
    yaml_path = None
    for root, dirs, files in os.walk(PROJECT_DIR):
        if "data.yaml" in files:
            yaml_path = os.path.join(root, "data.yaml")
            break
    
    if yaml_path is None:
        print("错误: 未找到 data.yaml，请先运行 download_dataset.py")
        sys.exit(1)
    
    print(f"使用配置: {yaml_path}")
    
    model = YOLO("yolov8n.pt")  # COCO 预训练权重
    
    results = model.train(
        data=yaml_path,
        epochs=200,
        imgsz=640,
        batch=32,
        lr0=0.001,           # 迁移学习，低学习率
        lrf=0.01,            # 最终学习率 = lr0 * lrf
        optimizer="SGD",     # SGD+momentum，泛化更好
        momentum=0.937,
        weight_decay=5e-4,
        warmup_epochs=3,
        warmup_momentum=0.8,
        cos_lr=True,          # 余弦退火
        close_mosaic=10,      # 最后10个epoch关闭Mosaic
        mosaic=1.0,
        mixup=0.1,
        hsv_h=0.015,
        hsv_s=0.7,
        hsv_v=0.4,
        degrees=10.0,
        translate=0.1,
        scale=0.5,
        shear=2.0,
        flipud=0.2,
        fliplr=0.5,
        project=os.path.join(PROJECT_DIR, "runs"),
        name="train",
        exist_ok=True,
        pretrained=True,
        device=0,
        workers=8,
        seed=42,
        val=True,
        save=True,
        save_period=20,
        plots=True,
    )
    
    # 保存最佳模型到 weights/
    best_pt = os.path.join(PROJECT_DIR, "runs", "train", "weights", "best.pt")
    export_path = os.path.join(PROJECT_DIR, "weights", "facade_crack_yolov8n.pt")
    if os.path.exists(best_pt):
        import shutil
        shutil.copy2(best_pt, export_path)
        print(f"\n最佳模型已复制到: {export_path}")
    
    return results

if __name__ == "__main__":
    train()
    
    # 训练完成后自动运行后处理
    print("\n" + "=" * 50)
    print("训练完成，自动运行后处理...")
    print("=" * 50)
    import subprocess
    post = os.path.join(PROJECT_DIR, "post_train.py")
    subprocess.run([sys.executable, post], cwd=PROJECT_DIR)
