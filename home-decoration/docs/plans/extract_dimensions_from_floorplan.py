"""
从户型图图片中提取房间尺寸信息
"""
import cv2
import numpy as np
from PIL import Image
import json

# 读取图片
img_path = r"D:\your-mcp-proxy\AITY_VIP\home-decoration\references\户型图0316.jpg"
img = cv2.imread(img_path)

if img is None:
    print("错误：无法读取图片")
    exit(1)

# 获取图片尺寸
height, width = img.shape[:2]
print(f"图片尺寸: {width} × {height}")
print(f"图片比例: {width/height:.2f}:1")

# 增强对比度以便更好地识别文字和标注
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 应用自适应阈值处理
thresh = cv2.adaptiveThreshold(
    gray, 255,
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY,
    11, 2
)

# 保存处理后的图片
cv2.imwrite(r"D:\your-mcp-proxy\AITY_VIP\home-decoration\references\户型图0316-processed.png", thresh)

print("\n=== 户型图分析 ===")
print(f"原始图片: {img_path}")
print(f"处理后图片: 户型图0316-processed.png")
print("\n请查看处理后的图片，识别以下信息：")
print("1. 各房间的尺寸标注")
print("2. 各房间的面积标注")
print("3. 总建筑面积标注")
print("4. 轴线尺寸标注")

# 尝试检测文字区域（使用轮廓检测）
contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# 过滤小的轮廓
min_area = 100
text_regions = []
for contour in contours:
    area = cv2.contourArea(contour)
    if area > min_area:
        x, y, w, h = cv2.boundingRect(contour)
        # 检查是否是文字形状（宽度小于高度的3倍，高度大于10像素）
        if w < h * 3 and h > 10:
            text_regions.append((x, y, w, h))

print(f"\n检测到 {len(text_regions)} 个可能的文字区域")

# 保存文字区域信息
with open(r"D:\your-mcp-proxy\AITY_VIP\home-decoration\references\text_regions.json", "w") as f:
    json.dump(text_regions, f)

print("\n建议：")
print("1. 查看原始图片，手动识别尺寸标注")
print("2. 查看处理后图片，对比度更高，可能更容易识别")
print("3. 如果有OCR工具，可以尝试文字识别")
