"""
评估脚本: 在测试集上运行模型并输出完整指标
用法:
  python eval.py                          # 评估测试集
  python eval.py --source test_images/    # 评估指定路径
"""
import os
import sys
import argparse
import json
from ultralytics import YOLO

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))


def find_model():
    """查找训练好的模型权重"""
    paths = [
        os.path.join(PROJECT_DIR, "weights", "facade_crack_yolov8n.pt"),
        os.path.join(PROJECT_DIR, "runs", "train", "weights", "best.pt"),
    ]
    for p in paths:
        if os.path.exists(p):
            return p
    return None


def find_test_images():
    """查找测试集图片目录"""
    yaml_path = os.path.join(PROJECT_DIR, "data.yaml")
    if os.path.exists(yaml_path):
        with open(yaml_path, 'r') as f:
            for line in f:
                if line.startswith('test:'):
                    test_path = line.split(':', 1)[1].strip()
                    full = os.path.join(PROJECT_DIR, test_path)
                    if os.path.exists(full):
                        return full
                    break
    # fallback
    fallback = os.path.join(PROJECT_DIR, "test", "images")
    if os.path.exists(fallback):
        return fallback
    return None


def evaluate(model_path, source, conf=0.001, iou=0.6):
    """在测试集上运行验证评估"""
    print(f"模型: {model_path}")
    print(f"数据: {source}")
    model = YOLO(model_path)

    results = model.val(
        data=os.path.join(PROJECT_DIR, "data.yaml"),
        conf=conf,
        iou=iou,
        split="test",
        device=0,
        project=os.path.join(PROJECT_DIR, "runs"),
        name="eval",
        exist_ok=True,
    )

    # 输出关键指标
    metrics = {
        "mAP50": float(results.box.map50),
        "mAP50-95": float(results.box.map),
        "precision": float(results.box.mp),
        "recall": float(results.box.mr),
    }
    print("\n" + "=" * 40)
    print("评估指标:")
    print(f"  mAP@0.5:    {metrics['mAP50']:.4f}")
    print(f"  mAP@0.5:0.95:{metrics['mAP50-95']:.4f}")
    print(f"  Precision:  {metrics['precision']:.4f}")
    print(f"  Recall:     {metrics['recall']:.4f}")
    print("=" * 40)

    # 保存指标
    metrics_path = os.path.join(PROJECT_DIR, "runs", "eval", "metrics.json")
    os.makedirs(os.path.dirname(metrics_path), exist_ok=True)
    with open(metrics_path, 'w') as f:
        json.dump(metrics, f, indent=2)
    print(f"指标已保存: {metrics_path}")

    # 逐类指标
    if hasattr(results, 'boxes') and hasattr(results.boxes, 'ap_class_index'):
        class_names = model.names
        print("\n逐类AP@0.5:")
        for i, ap in enumerate(results.boxes.ap50):
            name = class_names.get(i, f"class_{i}")
            print(f"  {name}: {ap:.4f}")

    return metrics


def main():
    parser = argparse.ArgumentParser(description="Facade Crack Detection Evaluation")
    parser.add_argument("--source", type=str, default=None,
                        help="测试数据路径（默认自动查找）")
    parser.add_argument("--model", type=str, default=None,
                        help="模型权重路径（默认自动查找）")
    parser.add_argument("--conf", type=float, default=0.001,
                        help="验证时的置信度阈值")
    parser.add_argument("--iou", type=float, default=0.6,
                        help="验证时的IoU阈值")
    args = parser.parse_args()

    model_path = args.model or find_model()
    if not model_path:
        print("错误: 未找到模型权重。请先运行 train.py")
        print("搜索路径: weights/facade_crack_yolov8n.pt")
        print("         runs/train/weights/best.pt")
        sys.exit(1)

    source = args.source or find_test_images()
    if not source:
        print("错误: 未找到测试集。请先运行 download_dataset.py")
        sys.exit(1)

    evaluate(model_path, source, conf=args.conf, iou=args.iou)


if __name__ == "__main__":
    main()
