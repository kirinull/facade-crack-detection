"""
演示视频生成脚本: 下载输入视频 → 运行检测 → 输出标注视频
用法:
  python demo.py                                    # 交互式选择
  python demo.py --url "https://..."                # 指定视频URL下载+检测
  python demo.py --source my_video.mp4              # 本地视频直接检测
"""
import os
import sys
import argparse
import subprocess

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
DEMO_DIR = os.path.join(PROJECT_DIR, "demo_videos")

# 推荐的演示视频（手动下载）
RECOMMENDED_VIDEOS = {
    "B站": [
        {
            "title": "石家庄1984年入住的第一批高层电梯房现状实拍",
            "url": "https://www.bilibili.com/video/BV1e84y1K7Wx",
            "note": "老旧建筑外墙，17万播放，适合裂缝检测演示"
        },
        {
            "title": "外墙开裂有一条大裂缝",
            "url": "https://www.bilibili.com/video/BV15jHJeREEK",
            "note": "明确有裂缝特写"
        },
        {
            "title": "老旧小区阳台外墙开裂脱落加固维修",
            "url": "https://www.bilibili.com/video/BV1aNRWYWE1T",
            "note": "外墙缺陷明显"
        },
        {
            "title": "【空镜素材】高楼大厦/摩天大楼/公寓",
            "url": "https://www.bilibili.com/video/BV1e1421b7XX",
            "note": "高清建筑外墙素材，3分45秒"
        },
        {
            "title": "可商用视频素材｜高端住宅小区设计现代生态建筑",
            "url": "https://www.bilibili.com/video/BV1GQNazeE5f",
            "note": "可商用，5分47秒"
        },
    ],
    "YouTube": [
        {
            "title": "Exterior Building Drone Inspection Video",
            "url": "https://www.youtube.com/watch?v=ZvgJvm72C2o",
            "note": "无人机建筑外墙巡检，5分38秒"
        },
        {
            "title": "High Rise Building Inspection by UAV 2015 in 4K",
            "url": "https://www.youtube.com/watch?v=o1FpUMud7Gg",
            "note": "4K无人机建筑检测，发现缺陷"
        },
    ]
}


def list_videos():
    """列出推荐视频"""
    print("\n" + "=" * 60)
    print("  推荐演示视频（下载后放到 demo_videos/ 目录）")
    print("=" * 60)
    for platform, videos in RECOMMENDED_VIDEOS.items():
        print(f"\n  [{platform}]")
        for i, v in enumerate(videos, 1):
            print(f"    {i}. {v['title']}")
            print(f"       {v['url']}")
            print(f"       {v['note']}")
    print("\n" + "=" * 60)
    print("  下载工具: pip install you-get (B站) / yt-dlp (YouTube)")
    print("=" * 60)


def find_local_videos():
    """查找本地视频"""
    if not os.path.exists(DEMO_DIR):
        return []
    videos = []
    for f in os.listdir(DEMO_DIR):
        if f.endswith(('.mp4', '.avi', '.mov', '.mkv', '.webm')):
            videos.append(os.path.join(DEMO_DIR, f))
    return videos


def run_detection(source, conf=0.25):
    """运行检测"""
    print(f"\n运行检测: {source}")
    cmd = [
        sys.executable,
        os.path.join(PROJECT_DIR, "detect.py"),
        "--source", source,
        "--conf", str(conf),
    ]
    subprocess.run(cmd, cwd=PROJECT_DIR)
    print(f"\n检测完成，结果在 runs/detect/predict/")


def main():
    parser = argparse.ArgumentParser(description="Facade Crack Detection Demo")
    parser.add_argument("--source", type=str, default=None,
                        help="本地视频路径（跳过下载）")
    parser.add_argument("--list", action="store_true",
                        help="列出推荐视频")
    parser.add_argument("--conf", type=float, default=0.25,
                        help="检测置信度阈值")
    args = parser.parse_args()

    if args.list:
        list_videos()
        return

    if args.source:
        if os.path.exists(args.source):
            run_detection(args.source, args.conf)
        else:
            print(f"错误: 文件不存在 {args.source}")
        return

    # 交互模式
    list_videos()

    videos = find_local_videos()
    if videos:
        print(f"\n本地找到 {len(videos)} 个视频:")
        for i, v in enumerate(videos):
            print(f"  [{i+1}] {os.path.basename(v)}")
        try:
            choice = input("\n选择视频编号 (回车跳过): ").strip()
            if choice.isdigit():
                idx = int(choice) - 1
                if 0 <= idx < len(videos):
                    run_detection(videos[idx], args.conf)
                    return
        except (EOFError, KeyboardInterrupt):
            pass

    print("\n请手动下载推荐视频到 demo_videos/ 目录，然后运行:")
    print("  python demo.py --source demo_videos/你的视频.mp4")


if __name__ == "__main__":
    main()
