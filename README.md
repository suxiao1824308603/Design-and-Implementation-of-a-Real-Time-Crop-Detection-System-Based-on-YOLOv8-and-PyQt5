# 基于YOLOv8和PyQt5的实时农作物检测系统

## 项目简介

本项目旨在实现一个面向精细农业场景的轻量化目标检测算法，并在端侧部署，结合YOLOv8深度学习模型与PyQt5图形界面，实现农作物与杂草的实时检测与可视化。系统支持图片、视频和摄像头实时检测，适用于田间自动化管理和智能农业应用。

## 主要功能

- 支持图片、视频和摄像头实时农作物检测
<div style="text-align: center; margin: 20px 0;">
  <div style="display: inline-block; background: #fff; padding: 10px; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); border: 1px solid #eaeaea;">
    <img src="UI.png" alt="用户界面示意图" style="max-width: 100%; height: auto; display: block; border-radius: 4px;" />
    <p style="margin-top: 12px; font-size: 16px; font-weight: bold; color: #333; font-family: sans-serif;">
    系统用户界面 (UI) 展示
    </p>
  </div>
</div

- 基于YOLOv8模型进行目标识别
<center class="center">
  <!-- 标签相关图 -->
  <div style="display: inline-block; text-align: center; margin: 5px;">
    <img src="runs/detect/train4/labels_correlogram.jpg" width="210"/>
    <p><strong>labels_correlogram</strong></p>
  </div>

  <!-- 标签分布图 -->
  <div style="display: inline-block; text-align: center; margin: 5px;">
    <img src="runs/detect/train4/labels.jpg" width="210"/>
    <p><strong>labels</strong></p>
  </div>
</center>

- PyQt5界面，操作简便，支持进度条与样式美化
- 检测结果可保存，支持多种模型权重切换
<center class="center">
  <!-- 示例 1 -->
  <div style="display: inline-block; text-align: center; margin: 5px;">
    <img src="runs/detect/train4/train_batch0.jpg" width="210"/>
    <p><strong>示例 1</strong></p>
  </div>

  <!-- 示例 2 -->
  <div style="display: inline-block; text-align: center; margin: 5px;">
    <img src="runs/detect/train4/train_batch1.jpg" width="210"/>
    <p><strong>示例 2</strong></p>
  </div>

  <!-- 示例 3 -->
  <div style="display: inline-block; text-align: center; margin: 5px;">
    <img src="runs/detect/train4/train_batch2.jpg" width="210"/>
    <p><strong>示例 3</strong></p>
  </div>
</center>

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
