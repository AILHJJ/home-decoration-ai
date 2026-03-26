"""
分析户型图图片，提取详细的房间布局信息
"""
import cv2
import numpy as np
from PIL import Image
import json

# 读取图片
img_path = r"D:\your-mcp-proxy\AITY_VIP\home-decoration\references\平面图0316.png"
img = cv2.imread(img_path)

if img is None:
    print("错误：无法读取图片")
    exit(1)

# 获取图片尺寸
height, width = img.shape[:2]
print(f"图片尺寸: {width} × {height}")
print(f"图片比例: {width/height:.2f}:1")

# 显示图片基本信息
print("\n=== 户型图分析 ===")
print("\n请查看图片，我需要根据实际图片内容来分析房间布局")
print("图片路径:", img_path)

# 保存为更高对比度的图片以便分析
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imwrite(r"D:\your-mcp-proxy\AITY_VIP\home-decoration\references\平面图0316-gray.png", gray)

print("\n灰度图已保存到: 平面图0316-gray.png")
print("请手动查看图片并描述房间布局")
