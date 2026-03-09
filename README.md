
# 基于YOLOv8和PyQt5的实时农作物检测系统

## 项目简介
本项目旨在实现一个面向精细农业场景的轻量化目标检测算法，并在端侧部署，结合YOLOv8深度学习模型与PyQt5图形界面，实现农作物与杂草的实时检测与可视化。系统支持图片、视频和摄像头实时检测，适用于田间自动化管理和智能农业应用。

## 主要功能
- 支持图片、视频和摄像头实时农作物检测
- 基于YOLOv8模型进行目标识别
- PyQt5界面，操作简便，支持进度条与样式美化
- 检测结果可保存，支持多种模型权重切换
- 支持自定义数据集训练与模型部署

## 文件结构
- MainProgram.py：主程序入口，集成界面与检测逻辑
- detect_tools.py：检测工具函数，绘制检测框等
- UIProgram/：界面相关文件，包括UI设计、样式、资源等
- requirements.txt：依赖库列表
- yolov8n.pt、models/weights/：预训练模型权重
- datasets/：数据集存放目录
- train.py：模型训练脚本
- results.csv：检测结果记录

## 安装与运行
1. 安装依赖：
	```
	pip install -r requirements.txt
	```
2. 启动主程序：
	```
	python MainProgram.py
	```
3. 按界面提示选择图片、视频或摄像头进行检测。

## 依赖环境
- Python 3.8+
- PyQt5
- ultralytics (YOLOv8)
- opencv-python
- numpy
- torch

详细依赖见 requirements.txt。

## 模型训练
如需自定义训练，请将数据集放入 datasets/，并运行 train.py。训练参数可在 args.yaml 中配置，训练结果和权重将保存在 runs/detect/train*/weights/。

## 参考与致谢
- [YOLOv8官方文档](https://github.com/ultralytics/ultralytics)
- PyQt5官方文档
