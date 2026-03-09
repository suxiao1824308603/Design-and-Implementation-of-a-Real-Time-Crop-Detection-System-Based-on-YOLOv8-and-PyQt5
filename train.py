#coding:utf-8
from ultralytics import YOLO
import copy

# 加载模型
model = YOLO("yolov8n.pt")  # 加载预训练模型
# model.model = copy.deepcopy(model.model)
# Use the model
if __name__ == '__main__':
    # Use the model
    results = model.train(data='./CWC_dataset/CWC_dataset/YOLO_txt/data.yaml', epochs=250, batch=4)  # 训练模型
    # 将模型转为onnx格式
    # success = model.export(format='onnx')



