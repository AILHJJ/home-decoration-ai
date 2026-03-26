#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成前3张关键图片进行测试 - 基于正确的户型图理解
"""

import requests
import json
import os
import time
from datetime import datetime

# API配置
API_KEY = "sk-VSGOymC35G1R2MossTYJX744VjNwKEsIxg65K77vbtZM6l46"
BASE_URL = "https://api.lingyaai.cn"

# 输出目录
OUTPUT_DIR = "D:\\your-mcp-proxy\\AITY_VIP\\home-decoration\\screenshots\\3D效果图-修正版"


def generate_image(prompt, image_name, model="gpt-image-1"):
    """
    调用API生成图片

    Args:
        prompt: 图片生成提示词
        image_name: 图片保存文件名
        model: 使用的模型（默认gpt-image-1）

    Returns:
        image_url: 生成的图片URL，失败返回None
    """
    print("\n" + "=" * 80)
    print(f"正在生成: {image_name}")
    print("=" * 80)

    endpoint = f"{BASE_URL}/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "max_tokens": 1000
    }

    try:
        print(f"使用模型: {model}")
        print(f"提示词长度: {len(prompt)} 字符")
        print("\n开始调用API...")

        start_time = time.time()
        response = requests.post(endpoint, headers=headers, json=data, timeout=180)
        end_time = time.time()
        elapsed_time = end_time - start_time

        print(f"API响应时间: {elapsed_time:.2f}秒")
        print(f"状态码: {response.status_code}")

        if response.status_code == 200:
            result = response.json()

            # 提取图片URL
            if 'choices' in result and len(result['choices']) > 0:
                content = result['choices'][0].get('message', {}).get('content', '')

                # 从Markdown格式中提取图片URL
                # 格式: ![image](URL)
                if '![image](' in content:
                    start = content.find('![image](') + len('![image](')
                    end = content.find(')', start)
                    image_url = content[start:end]

                    print(f"\n[SUCCESS] 图片生成成功！")
                    print(f"图片URL: {image_url}")

                    # 保存图片信息
                    info_file = os.path.join(OUTPUT_DIR, f"{image_name}_信息.txt")
                    with open(info_file, 'w', encoding='utf-8') as f:
                        f.write(f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                        f.write(f"模型: {model}\n")
                        f.write(f"耗时: {elapsed_time:.2f}秒\n")
                        f.write(f"图片URL: {image_url}\n")
                        f.write(f"\n完整提示词:\n{prompt}\n")
                        f.write(f"\nAPI响应:\n{content}\n")

                    print(f"信息已保存到: {info_file}")

                    # 尝试下载图片
                    print(f"\n正在下载图片...")
                    try:
                        img_response = requests.get(image_url, stream=True, timeout=60)
                        if img_response.status_code == 200:
                            img_path = os.path.join(OUTPUT_DIR, f"{image_name}.png")
                            with open(img_path, 'wb') as f:
                                for chunk in img_response.iter_content(1024):
                                    f.write(chunk)
                            print(f"[SUCCESS] 图片已保存到: {img_path}")
                            return image_url
                        else:
                            print(f"[WARNING] 下载失败，状态码: {img_response.status_code}")
                            print(f"请手动下载图片: {image_url}")
                            return image_url
                    except Exception as e:
                        print(f"[WARNING] 下载出错: {e}")
                        print(f"请手动下载图片: {image_url}")
                        return image_url

                else:
                    print(f"[ERROR] 响应中未找到图片URL")
                    print(f"响应内容:\n{content}")
                    return None

        else:
            print(f"[ERROR] API调用失败")
            print(f"响应内容:\n{response.text}")
            return None

    except requests.exceptions.Timeout:
        print(f"[ERROR] 请求超时（180秒）")
        return None

    except Exception as e:
        print(f"[ERROR] 发生错误: {e}")
        import traceback
        traceback.print_exc()
        return None


def main():
    """主函数：生成前3张关键图片 - 基于正确的户型图理解"""

    print("\n" + "=" * 80)
    print("生成前3张关键图片 - 测试脚本（基于正确的户型图理解）")
    print("=" * 80)
    print(f"\n输出目录: {OUTPUT_DIR}")
    print(f"API地址: {BASE_URL}")
    print(f"使用模型: gpt-image-1")
    print("\n关键修正:")
    print("- 入户门在户型西侧（左侧）")
    print("- 进门左侧是卫生间，右侧是客餐厅")
    print("- 厨房朝北（重要！）")
    print("- 北阳台连厨房，南阳台连客厅")

    # 确保输出目录存在
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # 第1张：01-入户门看全屋（修正版）
    prompt1 = """
奶油风现代简约3D效果图，从入户门看全屋，俯视斜45度视角，照片级真实渲染，8K分辨率

视角位置：站在入户门内（入户门位于户型西侧），向前看室内空间

正前方：客餐厅一体化大空间
- 这是一个开阔的客餐厅区域
- 可见整个客餐厅的前后关系

左手边（西侧）：卫生间
- 可见卫生间入口（4.04㎡）
- 墙面：奶油白色乳胶漆
- 地面：浅灰色柔光砖

右手边（东侧）：客餐厅大空间入口
- 这是主要的视觉中心
- 整个客餐厅一体化设计

客餐厅内部空间（从前到后）：

前侧（南侧，近入户门）：客厅区域（35.45㎡，很大）
- 地面：浅灰色哑光地砖（800×800mm）
- 墙面：奶油白色乳胶漆（#FFF8E7）
- 中间区域：L型沙发（3.2×2.0m），米白色布艺，靠客厅南墙或西墙
- 茶几：圆形（直径1m），岩板台面+原木色底座
- 南墙：南阳台推拉门（玻璃门，可见南阳台）
- 照明：筒灯4盏，3000K暖光

后侧（北侧，远离入户门）：餐厅+厨房区域
- 餐厅（6.2㎡，紧凑）：在东侧
  - 岛台（1.2×0.6m）：白色岩板台面+奶油色柜体
  - 餐桌（1.4×0.8m）：原木色实木贴皮
  - 餐边柜：到顶设计，奶油色模压板
  - 照明：岛台吊灯1盏，筒灯3-4盏

- 厨房：在西侧，朝北（重要！）
  - 可见厨房入口
  - U型橱柜设计
  - 北墙：北阳台门洞或窗户
  - 地面：浅色防滑瓷砖

重要空间关系：
- 入户门在西侧（左侧）
- 进门左侧是卫生间
- 进门右侧是客餐厅大空间
- 客餐厅南侧是客厅（大）
- 客餐厅北侧是餐厅+厨房
- 厨房在西侧，朝北
- 北阳台连厨房，南阳台连客厅

空间层次：
- 第1层：入户门区域（西侧）
- 第2层：左侧卫生间，右侧客餐厅入口
- 第3层：客餐厅南侧（客厅，大）
- 第4层：客餐厅北侧（餐厅+厨房）

材质细节：
- 墙面：奶油白色乳胶漆（#FFF8E7），低饱和度
- 客餐厅地面：800×800mm浅灰色哑光地砖
- 吊顶：白色平顶
- 柜体：奶油色模压板 + 局部木纹点缀

光照与氛围：
- 整体光照：明亮舒适，3000K暖光
- 阴影：真实
- 氛围：温馨治愈，奶油风纯粹

风格与色调：
- 主色调：奶油白色（#FFF8E7），70%
- 点缀色：浅橡木色（#D4B996），20%
- 强调色：黑色/深灰，10%
- 风格：现代简约奶油风，温馨治愈

重要标注：
- "入户门在西侧，左侧卫生间，右侧客餐厅"
- "客厅在南侧（大），餐厅厨房在北侧"
- "厨房朝北"

技术要求：
- 俯视斜45度视角（Isometric View）
- 强烈3D效果，空间层次分明
- 照片级真实渲染，8K分辨率
- 真实材质和光影
- 清晰展示入户门→卫生间（左）+客餐厅（右）的空间关系
- 色彩准确（奶油白色#FFF8E7为主色调）
"""

    # 第2张：02-客餐厅全景（修正版）
    prompt2 = """
奶油风现代简约3D效果图，客餐厅全景，南北视角，俯视斜45度视角，照片级真实渲染，8K分辨率

视角位置：站在客餐厅中央，展现南北通透的空间关系

客餐厅整体布局：

南侧：客厅区域（35.45㎡，很大）
- 这是一个宽敞的客厅空间
- 南墙：南阳台推拉门（大玻璃门，可见南阳台）
- 南阳台：朝南，7.93㎡，很大，休闲型
  - 绿植区：多盆绿植（龟背竹、琴叶榕等）
  - 休闲椅：1-2把，藤编或布艺
  - 落地窗，自然光充足
- 客厅内部：
  - L型沙发（3.2×2.0m），米白色布艺
  - 茶几：圆形（直径1m），岩板台面+原木色底座
  - 墙面：奶油白色乳胶漆（#FFF8E7）
  - 地面：800×800mm浅灰色哑光地砖
  - 照明：筒灯4盏，3000K暖光

北侧：餐厅+厨房区域

餐厅（6.2㎡，紧凑，在东侧）：
- 岛台（1.2×0.6m）：白色岩板台面+奶油色柜体
- 餐桌（1.4×0.8m）：原木色实木贴皮
- 餐椅：4-6把，奶油色/浅灰色布艺
- 餐边柜（2.4m高）：到顶设计，奶油色模压板
- 照明：岛台吊灯1盏，筒灯3-4盏，3000K暖光

厨房（在西侧，朝北）：
- 入口：可见U型橱柜布局
- 北墙：北阳台门洞或窗户（朝北）
- 北阳台：朝北，2.27㎡，连厨房，生活服务型
  - 洗衣机：滚筒式，白色
  - 烘干机：洗衣机旁
  - 晾晒架：天花板挂式
- 厨房内部：
  - 橱柜：U型布局，奶油色模压板
  - 台面：白色岩板或石英石
  - 地面：浅色防滑瓷砖

空间关系：
- 南侧：大客厅（35.45㎡）+ 南阳台（朝南）
- 北侧：餐厅（6.2㎡）+ 厨房（朝北）+ 北阳台（朝北）
- 东西通透：客厅到餐厅到厨房
- 南北通透：南阳台到客厅到餐厅到北阳台

材质与色调：
- 主色调：奶油白色（#FFF8E7），70%
- 点缀色：浅橡木色（#D4B996），20%
- 强调色：黑色/深灰，10%

重要标注：
- "客餐厅南北通透 - 南侧客厅（35.45㎡），北侧餐厅厨房"
- "厨房朝北，北阳台连厨房"
- "客厅朝南，南阳台连客厅"
- "南北双阳台设计"

技术要求：
- 俯视斜45度视角
- 展现客餐厅南北通透关系
- 强烈3D效果，空间层次分明
- 照片级真实渲染，8K分辨率
- 清晰展示南北双阳台的位置关系
- 色彩准确
"""

    # 第3张：17-南北双阳台对比（修正版）
    prompt3 = """
奶油风现代简约南北双阳台3D效果图，俯视斜45度视角，照片级真实渲染，8K分辨率

视角：高空俯视，展示南北双阳台位置关系，高度3m，俯视45度

北阳台（连厨房）：
- 位置：厨房北侧，与厨房相连
- 朝向：北向（朝北）
- 尺寸：2.373m × 2.774m
- 面积：2.27㎡
- 功能：生活服务型，洗衣晾晒
- 设施细节：
  - 洗衣机：滚筒式，白色，可见操作面板
  - 烘干机：洗衣机旁，白色
  - 小型洗手池：角落，白色陶瓷
  - 晾晒架：天花板挂式，可升降
  - 收纳柜：侧墙，奶油色
- 地面：防滑瓷砖，浅灰色
- 与厨房连接：门洞或开敞式
- 窗户：北墙窗户，朝北
- 标注文字："北阳台 - 生活服务，洗衣晾晒，2.27㎡（朝北）"

南阳台（连客厅）：
- 位置：客厅南侧，与客厅相连
- 朝向：南向（朝南）
- 尺寸：5.397m × 1.469m
- 面积：7.93㎡（很大）
- 功能：纯休闲型，纳入客厅
- 设施细节：
  - 绿植区：多盆绿植（龟背竹、琴叶榕、绿萝等）
  - 休闲椅：1-2把，藤编或布艺
  - 边桌：1个
- 地面：浅灰色地砖（与客厅同）
- 与客厅连接：推拉门打开
- 窗户：落地窗，朝南
- 标注文字："南阳台 - 休闲区，纳入客厅，7.93㎡（朝南）"

客厅和餐厅（中间区域）：
- 客厅（南侧）：35.45㎡，宽敞
  - L型沙发（3.2×2.0m），米白色
  - 茶几（圆形，直径1m）
  - 南阳台推拉门
- 餐厅（北侧）：6.2㎡，紧凑
  - 岛台（1.2×0.6m）
  - 餐桌（1.4×0.8m）
  - 厨房入口（可见）

对比展示：
- 北阳台：2.27㎡ vs 南阳台：7.93㎡（南阳台大3.5倍）
- 北阳台：生活服务型 vs 南阳台：休闲型
- 北阳台：朝北 vs 南阳台：朝南

重要标注：
- 北阳台连厨房（朝北），生活服务型
- 南阳台连客厅（朝南），休闲型
- 厨房朝北（重要！）
- 南阳台朝南（重点！）

技术要求：
- 俯视斜45度视角
- 高空俯视，同时展示南北双阳台
- 强烈3D效果，空间层次分明
- 照片级真实渲染，8K分辨率
- 清晰展示南北双阳台的位置和功能差异
- 色彩准确（奶油白色#FFF8E7）
"""

    # 生成3张图片
    images = [
        (prompt1, "01-入户门看全屋-修正版"),
        (prompt2, "02-客餐厅全景-修正版"),
        (prompt3, "17-南北双阳台对比-修正版"),
    ]

    results = []
    total_start = time.time()

    for i, (prompt, name) in enumerate(images, 1):
        print(f"\n\n进度: {i}/{len(images)}")

        url = generate_image(prompt, name, model="gpt-image-1")
        results.append((name, url))

        # 如果不是最后一张，等待几秒避免请求过快
        if i < len(images):
            print("\n等待5秒后继续...")
            time.sleep(5)

    total_end = time.time()
    total_time = total_end - total_start

    # 输出总结
    print("\n\n" + "=" * 80)
    print("生成完成！")
    print("=" * 80)
    print(f"\n总耗时: {total_time:.2f}秒（约{total_time/60:.1f}分钟）")
    print(f"\n生成结果:")
    print("-" * 80)

    success_count = 0
    for name, url in results:
        if url:
            print(f"[OK] {name}.png")
            print(f"     URL: {url}")
            success_count += 1
        else:
            print(f"[FAIL] {name}.png - 生成失败")

    print("-" * 80)
    print(f"\n成功: {success_count}/{len(images)}")
    print(f"\n所有图片保存在: {OUTPUT_DIR}")

    print("\n" + "=" * 80)
    print("关键修正验证：")
    print("=" * 80)
    print("\n请检查生成的图片是否符合以下正确布局：")
    print("\n1. 入户门在西侧（左侧）")
    print("2. 进门左侧是卫生间")
    print("3. 进门右侧是客餐厅大空间")
    print("4. 客厅在南侧（大），餐厅厨房在北侧")
    print("5. 厨房朝北（重要！）")
    print("6. 北阳台连厨房，南阳台连客厅")
    print("\n如果确认图片正确，可以继续生成剩余图片")
    print("如果有偏差，请告诉我具体哪里不对，我会继续修正")

    print("\n" + "=" * 80)


if __name__ == "__main__":
    main()
