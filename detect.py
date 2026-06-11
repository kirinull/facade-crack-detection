"""
推理脚本: 对图片/视频/摄像头运行裂缝检测
用法:
  python detect.py --source test_images/           # 图片目录
  python detect.py --source test.jpg               # 单张图片
  python detect.py --source demo.mp4               # 视频
  python detect.py --source test.jpg --conf 0.4    # 自定义置信度阈值
"""
import os
import sys
import argparse
from ultralytics import YOLO

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

def detect(source, conf=0.25, iou=0.45, save=True, show=False):
    # 查找模型权重
    model_path = os.path.join(PROJECT_DIR, "weights", "facade_crack_yolov8n.pt")
    if not os.path.exists(model_path):
        # fallback: 查找 runs 目录下的 best.pt
        for root, dirs, files in os.walk(os.path.join(PROJECT_DIR, "runs")):
            if "best.pt" in files:
                model_path = os.path.join(root, "best.pt")
                break
    
    if not os.path.exists(model_path):
        print("错误: 未找到模型权重，请先运行 train.py")
        print(f"搜索路径: {PROJECT_DIR}/weights/facade_crack_yolov8n.pt")
        print(f"         {PROJECT_DIR}/runs/train/weights/best.pt")
        sys.exit(1)
    
    print(f"加载模型: {model_path}")
    model = YOLO(model_path)
    
    output_dir = os.path.join(PROJECT_DIR, "runs", "detect")
    
    results = model.predict(
        source=source,
        conf=conf,
        iou=iou,
        save=save,
        show=show,
        project=output_dir,
        name="predict",
        exist_ok=True,
        device=0,
    )
    
    if save:
        print(f"\n推理结果保存至: {output_dir}/predict/")
    
    return results

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Facade Crack Detection Inference")
    parser.add_argument("--source", type=str, default="test.jpg",
                        help="输入源: 图片路径/目录/视频文件")
    parser.add_argument("--conf", type=float, default=0.25,
                        help="置信度阈值 (0-1)")
    parser.add_argument("--iou", type=float, default=0.45,
                        help="NMS IoU 阈值 (0-1)")
    parser.add_argument("--show", action="store_true",
                        help="实时显示结果")
    parser.add_argument("--no-save", action="store_true",
                        help="不保存结果")
    args = parser.parse_args()
    
    detect(args.source, conf=args.conf, iou=args.iou, 
           save=not args.no_save, show=args.show)
