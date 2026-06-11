"""
从 Roboflow 下载 Facade Condition Intelligence 数据集
数据集: yunisss-workspace/facade-condition-intelligence/3
导出格式: YOLOv11 (兼容 ultralytics YOLOv8 训练)
"""
import os
import sys
from roboflow import Roboflow

API_KEY = "YcSobyq9P6MT0X9n1dEH"
WORKSPACE = "yunisss-workspace"
PROJECT = "facade-condition-intelligence"
VERSION = 3
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

def download():
    rf = Roboflow(api_key=API_KEY)
    project = rf.workspace(WORKSPACE).project(PROJECT)
    version = project.version(VERSION)
    
    print(f"正在下载数据集: {WORKSPACE}/{PROJECT}/v{VERSION}")
    print(f"类别: {project.classes}")
    print(f"图片数量: {project.images}")
    
    dataset = version.download("yolov11", location=PROJECT_DIR)
    dataset_path = dataset.location
    
    print(f"数据集已下载到: {dataset_path}")
    
    # 修正 data.yaml 路径
    yaml_path = os.path.join(dataset_path, "data.yaml")
    if os.path.exists(yaml_path):
        with open(yaml_path, 'r', encoding='utf-8') as f:
            content = f.read()
        content = content.replace('../train/images', 'train/images')
        content = content.replace('../valid/images', 'valid/images')
        content = content.replace('../test/images', 'test/images')
        with open(yaml_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"data.yaml 路径已修正: {yaml_path}")
        print(content)
    else:
        print("警告: 未找到 data.yaml")

if __name__ == "__main__":
    download()
