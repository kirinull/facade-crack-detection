"""
实时视频检测: 逐帧推理+即时窗口显示
用法:
  python live_detect.py                              # 默认摄像头
  python live_detect.py --video demo.mp4             # 视频文件
  python live_detect.py --video demo.mp4 --conf 0.2  # 自定义阈值
  python live_detect.py --cam                        # 强制摄像头
"""
import cv2
import sys
import os
import argparse
from ultralytics import YOLO

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

# 颜色映射
COLORS = {
    0: (255, 0, 0),     # Crack - 蓝色
    1: (0, 255, 255),   # Efflorescence - 青色
    2: (255, 255, 255), # Spalling - 白色
    3: (0, 255, 0),     # Wire - 绿色
}
NAMES = {0: "Crack", 1: "Efflorescence", 2: "Spalling", 3: "Wire"}


def find_model():
    paths = [
        os.path.join(PROJECT_DIR, "weights", "facade_crack_yolov8n.pt"),
        os.path.join(PROJECT_DIR, "runs", "train", "weights", "best.pt"),
    ]
    for p in paths:
        if os.path.exists(p):
            return p
    return None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--video", type=str, default=None, help="视频路径")
    parser.add_argument("--cam", action="store_true", help="使用摄像头")
    parser.add_argument("--conf", type=float, default=0.25, help="置信度阈值")
    args = parser.parse_args()

    model_path = find_model()
    if not model_path:
        print("错误: 未找到模型权重")
        sys.exit(1)

    print(f"模型: {model_path}")
    model = YOLO(model_path)

    # 选择输入源
    if args.cam:
        cap = cv2.VideoCapture(0)
        print("输入: 摄像头")
    elif args.video:
        if not os.path.exists(args.video):
            # 尝试 demo_videos 目录
            alt = os.path.join(PROJECT_DIR, "demo_videos", args.video)
            if os.path.exists(alt):
                args.video = alt
            else:
                print(f"错误: 视频不存在 {args.video}")
                sys.exit(1)
        cap = cv2.VideoCapture(args.video)
        print(f"输入: {args.video}")
    else:
        # 默认: 找 demo_videos 下第一个 mp4
        demo_dir = os.path.join(PROJECT_DIR, "demo_videos")
        videos = [f for f in os.listdir(demo_dir) if f.endswith(('.mp4', '.avi', '.mov'))] if os.path.exists(demo_dir) else []
        if videos:
            cap = cv2.VideoCapture(os.path.join(demo_dir, videos[0]))
            print(f"输入: demo_videos/{videos[0]}")
        else:
            cap = cv2.VideoCapture(0)
            print("输入: 摄像头")

    if not cap.isOpened():
        print("错误: 无法打开视频源")
        sys.exit(1)

    fps = cap.get(cv2.CAP_PROP_FPS)
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    print(f"FPS: {fps:.1f} | 总帧数: {total} | 置信度阈值: {args.conf}")
    print("按 Q 退出 | 按 空格 暂停")

    cv2.namedWindow("Facade Crack Detection - Real-time", cv2.WINDOW_NORMAL)
    cv2.resizeWindow("Facade Crack Detection - Real-time", 960, 720)

    frame_idx = 0
    paused = False

    while True:
        if not paused:
            ret, frame = cap.read()
            if not ret:
                break
            frame_idx += 1

            # 推理
            results = model(frame, conf=args.conf, device=0, verbose=False)

            # 绘制检测框
            annotated = results[0].plot()

            # 叠加帧号和FPS
            info = f"Frame: {frame_idx}/{total} | Conf: {args.conf}"
            cv2.putText(annotated, info, (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

            # 统计各类检出数
            if results[0].boxes is not None:
                cls_ids = results[0].boxes.cls.cpu().numpy()
                counts = {}
                for cid in cls_ids:
                    name = NAMES.get(int(cid), "?")
                    counts[name] = counts.get(name, 0) + 1
                y = 60
                for name, count in counts.items():
                    cv2.putText(annotated, f"{name}: {count}", (10, y),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.6, COLORS.get(list(NAMES.keys())[list(NAMES.values()).index(name)], (255,255,255)), 2)
                    y += 25

        cv2.imshow("Facade Crack Detection - Real-time", annotated if 'annotated' in dir() else frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('q') or key == 27:  # Q or Esc
            break
        elif key == ord(' '):  # 空格暂停
            paused = not paused
            if paused:
                print("⏸ 已暂停，按空格继续")

    cap.release()
    cv2.destroyAllWindows()
    print(f"\n完成。处理帧数: {frame_idx}")


if __name__ == "__main__":
    main()
