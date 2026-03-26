#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成4张关键效果图验证空间关系（坐北朝南版本）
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
    """调用API生成图片"""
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

        start_time = time.time()
        response = requests.post(endpoint, headers=headers, json=data, timeout=180)
        end_time = time.time()
        elapsed_time = end_time - start_time

        print(f"API响应时间: {elapsed_time:.2f}秒")

        if response.status_code == 200:
            result = response.json()

            if 'choices' in result and len(result['choices']) > 0:
                content = result['choices'][0].get('message', {}).get('content', '')

                if '![image](' in content:
                    start = content.find('![image](') + len('![image](')
                    end = content.find(')', start)
                    image_url = content[start:end]

                    print(f"[SUCCESS] 图片URL: {image_url}")

                    # 保存信息
                    info_file = os.path.join(OUTPUT_DIR, f"{image_name}_信息.txt")
                    with open(info_file, 'w', encoding='utf-8') as f:
                        f.write(f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                        f.write(f"模型: {model}\n")
                        f.write(f"耗时: {elapsed_time:.2f}秒\n")
                        f.write(f"图片URL: {image_url}\n")
                        f.write(f"\n完整提示词:\n{prompt}\n")
                    print(f"信息已保存: {info_file}")

                    # 下载图片
                    try:
                        img_response = requests.get(image_url, stream=True, timeout=60)
                        if img_response.status_code == 200:
                            img_path = os.path.join(OUTPUT_DIR, f"{image_name}.png")
                            with open(img_path, 'wb') as f:
                                for chunk in img_response.iter_content(1024):
                                    f.write(chunk)
                            print(f"[SUCCESS] 图片已保存: {img_path}")
                            return image_url
                    except Exception as e:
                        print(f"[WARNING] 下载失败: {e}")
                        return image_url

        else:
            print(f"[ERROR] API调用失败: {response.status_code}")
            return None

    except Exception as e:
        print(f"[ERROR] {e}")
        return None


def main():
    """生成4张关键图片"""

    print("\n" + "=" * 80)
    print("生成4张关键效果图 - 坐北朝南版本")
    print("=" * 80)
    print("\n[OK] 入户门在北侧（坐北朝南）")
    print("[OK] 左手客厅在南侧")
    print("[OK] 右手餐厅在北侧")
    print("[OK] 厨房在北边")

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # 第1张：01-入户门看全屋
    prompt1 = """奶油风现代简约3D效果图，从入户门看全屋，俯视斜45度视角，照片级真实渲染，8K分辨率

视角位置：站在入户门内（入户门在北侧），向前看室内空间

正前方：走廊（约1.2m宽）
- 地面：浅灰色哑光地砖（800×800mm）
- 墙面：奶油白色乳胶漆（#FFF8E7）
- 吊顶：白色平顶
- 照明：3000K暖光筒灯

左手边（西侧）：客厅（南侧，35.45㎡，非常大）
- 南墙（靠近走廊）：电视柜（3.0m长），白色悬浮设计
- 电视柜上方：投影幕布（120寸）
- 中间区域：L型沙发（3.2×2.0m），米白色布艺，靠西南墙角
- 茶几：圆形（直径1m），岩板台面+原木色底座
- 南墙：南阳台推拉门
- 墙面：奶油白色乳胶漆
- 地面：浅灰色哑光地砖
- 照明：筒灯4盏，3000K暖光

右手边（东侧）：餐厅（北侧，进门直接可见，6.2㎡，紧凑）
- 岛台（1.2×0.6m）：白色岩板台面+奶油色柜体
- 餐桌（1.4×0.8m）：原木色实木贴皮
- 餐椅：4-6把，奶油色/浅灰色布艺
- 餐厅往里走：厨房入口
- 墙面：奶油白色乳胶漆
- 地面：浅灰色哑光地砖
- 照明：岛台吊灯1盏，筒灯3-4盏，3000K暖光

重要空间关系：
- 入户门在北侧
- 左侧是客厅（西侧，南侧）
- 右侧是餐厅（东侧，北侧）
- 餐厅往里走才是厨房
- 厨房在北边（坐北朝南）
- 走廊连接客厅和餐厅

材质细节：
- 墙面：奶油白色乳胶漆（#FFF8E7）
- 客餐厅地面：800×800mm浅灰色哑光地砖
- 吊顶：白色平顶
- 柜体：奶油色模压板

光照与氛围：
- 整体光照：明亮舒适，3000K暖光
- 氛围：温馨治愈，奶油风纯粹

风格与色调：
- 主色调：奶油白色（#FFF8E7），70%
- 点缀色：浅橡木色（#D4B996），20%
- 强调色：黑色/深灰，10%

技术要求：
- 俯视斜45度视角
- 强烈3D效果，空间层次分明
- 照片级真实渲染，8K分辨率
- 真实材质和光影
- 清晰展示入户门→走廊→客厅/餐厅的空间关系
- 色彩准确（奶油白色#FFF8E7为主色调）"""

    # 第2张：02-走廊看客餐厅
    prompt2 = """奶油风现代简约3D效果图，从走廊看客厅和餐厅，俯视斜45度视角，照片级真实渲染，8K分辨率

视角位置：站在走廊中央，左右转动看客厅和餐厅

走廊（约1.2m宽）：
- 地面：浅灰色哑光地砖（800×800mm）
- 墙面：奶油白色乳胶漆（#FFF8E7）
- 吊顶：白色平顶
- 照明：3000K暖光筒灯

左手边（西侧）：客厅（南侧，35.45㎡，非常大）
- 南墙（靠近走廊）：电视柜（3.0m长），白色悬浮设计
- 电视柜上方：投影幕布（120寸）
- 中间区域：L型沙发（3.2×2.0m），米白色布艺，靠西南墙角
- 茶几：圆形（直径1m），岩板台面+原木色底座
- 南墙：南阳台推拉门
- 墙面：奶油白色乳胶漆
- 地面：浅灰色哑光地砖
- 照明：筒灯4盏，3000K暖光

右手边（东侧）：餐厅（北侧，6.2㎡，紧凑）
- 岛台（1.2×0.6m）：白色岩板台面+奶油色柜体
- 餐桌（1.4×0.8m）：原木色实木贴皮
- 餐椅：4-6把，奶油色/浅灰色布艺
- 餐厅深处：厨房入口（可见U型橱柜）
- 餐边柜（2.4m高）：到顶设计，奶油色模压板
- 墙面：奶油白色乳胶漆
- 地面：浅灰色哑光地砖
- 照明：岛台吊灯1盏，筒灯3-4盏，3000K暖光

空间关系：
- 左侧：客厅（西侧，南侧），宽敞明亮
- 右侧：餐厅（东侧，北侧），紧凑实用
- 走廊连接客餐厅
- 餐厅往里走才是厨房（在北边）

对比展示：
- 客厅：35.45㎡（非常大） vs 餐厅：6.2㎡（紧凑）
- 客厅在南侧 vs 餐厅在北侧
- 客厅电视墙靠近走廊 vs 餐厅岛台靠近走廊

重要标注：
- "走廊看客餐厅 - 左侧客厅（南侧），右侧餐厅（北侧）"
- "电视墙在南墙，靠近走廊"
- "餐厅往里走才是厨房，厨房在北边"

技术要求：
- 俯视斜45度视角
- 同时展示左右客餐厅
- 强烈3D效果，空间层次分明
- 照片级真实渲染，8K分辨率
- 清晰展示走廊连接客餐厅的关系
- 色彩准确"""

    # 第3张：03-客厅-主视角
    prompt3 = """奶油风现代简约客厅3D效果图，从南阳台看客厅，俯视斜45度视角，照片级真实渲染，8K分辨率

视角位置：站在南阳台推拉门外，看向客厅

客厅（35.45㎡，非常大）：
- 地面：浅灰色哑光地砖（800×800mm）
- 墙面：奶油白色乳胶漆（#FFF8E7）
- 吊顶：白色平顶

南墙（靠近走廊/入户门，重点）：
- 电视柜（3.0m长）：白色悬浮设计，底部留空15cm
- 电视柜上方：投影幕布（120寸，极米H3S投影仪）
- 电视柜两侧：装饰性绿植或摆件

中间区域：
- L型沙发（3.2×2.0m）：米白色布艺，靠西南墙角摆放
- 沙发靠背朝向南阳台（观赏者方向）
- 茶几：圆形（直径1m），岩板台面+原木色底座，在沙发前

北墙（远处）：
- 走廊和入户门区域

西墙：
- 满墙储物柜：奶油色模压板，收纳儿童用品
- 局部开放格：展示书籍、装饰品

东墙（连走廊）：
- 无遮挡，通透开放

活动区：
- 沙发前预留1.5m×2m空地，供小孩玩耍

照明：
- 筒灯4盏，3000K暖光
- 主灯：简约款吸顶灯
- 氛围灯：电视柜下方灯带（暖光）

重要标注：
- "客厅主视角 - 从南阳台看客厅"
- "电视墙在南墙（靠近走廊/入户门）"
- "沙发在中间/南侧，靠西南墙角"
- "客厅35.45㎡，非常宽敞"

材质细节：
- 墙面：奶油白色乳胶漆（#FFF8E7）
- 地面：浅灰色哑光地砖
- 电视柜：白色模压板，悬浮设计
- 沙发：米白色布艺，L型3.2×2.0m
- 茶几：岩板+原木色
- 储物柜：奶油色模压板

光照与氛围：
- 整体光照：明亮舒适，3000K暖光
- 南阳台自然光充足
- 氛围：温馨治愈，奶油风纯粹

技术要求：
- 俯视斜45度视角
- 强烈3D效果
- 照片级真实渲染，8K分辨率
- 真实材质和光影
- 色彩准确"""

    # 第4张：17-南北双阳台
    prompt4 = """奶油风现代简约南北双阳台3D效果图，俯视斜45度视角，照片级真实渲染，8K分辨率

视角：高空俯视，展示南北双阳台位置关系，高度3m，俯视45度

南阳台（连客厅）：
- 位置：客厅南侧，与客厅相连
- 朝向：南向
- 尺寸：5.397m × 1.469m
- 面积：7.93㎡（大！）
- 功能：主要生活服务型，洗衣晾晒
- 设施细节：
  - 洗衣机：滚筒式，白色
  - 烘干机：洗衣机旁，白色
  - 小型洗手池：角落，白色陶瓷
  - 晾晒架：天花板挂式，可升降
  - 收纳柜：侧墙，奶油色
- 地面：防滑瓷砖，浅灰色
- 与客厅连接：推拉门打开，融为一体
- 窗户：南墙窗户，朝南，自然光充足
- 光照：南向自然光，非常明亮
- 标注："南阳台 - 生活服务，洗衣晾晒，7.93㎡（朝南）"

北阳台（连厨房）：
- 位置：厨房北侧，与厨房相连
- 朝向：北向
- 尺寸：2.373m × 2.774m
- 面积：2.27㎡
- 功能：休闲辅助型
- 设施细节：
  - 小绿植：1-2盆，花盆白色或灰色陶瓷
  - 休闲椅：1把，藤编或布艺
  - 边桌：1个，放茶杯、书籍
- 地面：浅灰色地砖（与厨房同材质）
- 与厨房连接：门洞或开敞式
- 窗户：北墙窗户
- 标注："北阳台 - 休闲区，2.27㎡"

客厅和餐厅（中间区域，背景）：
- 客厅（南侧）：非常宽敞（35.45㎡）
  - L型沙发（3.2×2.0m），米白色
  - 电视柜（3.0m长）
  - 圆形茶几（直径1m）
  - 投影幕布（120寸）
  - 南阳台推拉门（可见）
- 餐厅（北侧）：紧凑实用（6.2㎡）
  - 岛台（1.2×0.6m）
  - 餐桌（1.4×0.8m）
  - 餐边柜（2.4m到顶）
  - 厨房入口（可见）
- 走廊：连接客厅和餐厅，约1.2m宽

空间细节：
- 墙面：奶油白色乳胶漆（#FFF8E7）
- 客厅地面：800×800mm浅灰色哑光地砖
- 餐厅地面：800×800mm浅灰色哑光地砖
- 厨房地面：浅色防滑瓷砖
- 南阳台地面：防滑瓷砖
- 北阳台地面：浅灰色地砖
- 吊顶：白色平顶
- 照明：3000K暖光，筒灯

光照与氛围：
- 南阳台：南侧自然光，非常明亮（朝南优势）
- 北阳台：北侧自然光，柔和明亮
- 客厅：天花板筒灯（4盏），3000K暖光
- 餐厅：岛台吊灯（1盏），筒灯（3-4盏），3000K暖光
- 整体光照：明亮舒适
- 阴影：真实

风格与色调：
- 主色调：奶油白色（#FFF8E7），低饱和度
- 点缀色：浅橡木色、浅灰色
- 强调色：黑色/深灰
- 风格：现代简约奶油风，温馨舒适
- 质感：照片级真实

重要标注：
- 南阳台连客厅（南侧），生活服务型，7.93㎡，朝南
- 北阳台连厨房（北侧），休闲型，2.27㎡
- 南北通透布局
- 厨房在北边
- 南阳台朝南（重点强调）
- 客厅非常宽敞（35.45㎡）
- 餐厅紧凑实用（6.2㎡）

对比展示：
- 南阳台：7.93㎡ vs 北阳台：2.27㎡（南阳台大3.5倍）
- 南阳台：生活服务型 vs 北阳台：休闲型
- 南阳台：朝南 vs 北阳台：朝北（南阳台采光更好）

技术要求：
- 俯视斜45度视角（Isometric View）
- 高空俯视，同时展示南北双阳台
- 强烈3D效果，空间层次分明
- 照片级真实渲染，8K分辨率
- 真实材质和光影
- 高细节
- 清晰展示南北双阳台的位置关系和功能差异
- 色彩准确（奶油白色#FFF8E7为主色调）"""

    # 生成4张图片
    images = [
        (prompt1, "01-入户门看全屋"),
        (prompt2, "02-走廊看客餐厅"),
        (prompt3, "03-客厅-主视角"),
        (prompt4, "17-南北双阳台"),
    ]

    results = []
    total_start = time.time()

    for i, (prompt, name) in enumerate(images, 1):
        print(f"\n\n进度: {i}/{len(images)}")

        url = generate_image(prompt, name, model="gpt-image-1")
        results.append((name, url))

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
            success_count += 1
        else:
            print(f"[FAIL] {name}.png")

    print("-" * 80)
    print(f"\n成功: {success_count}/{len(images)}")
    print(f"\n所有图片保存在: {OUTPUT_DIR}")

    print("\n" + "=" * 80)
    print("检查要点（坐北朝南）")
    print("=" * 80)
    print("\n[OK] 入户门在北侧")
    print("[OK] 左手是客厅（南侧）")
    print("[OK] 右手是餐厅（北侧）")
    print("[OK] 客厅电视墙在南墙")
    print("[OK] 餐厅进门直接可见")
    print("[OK] 厨房在北边")
    print("[OK] 南阳台连客厅")
    print("[OK] 北阳台连厨房")

    print("\n" + "=" * 80)


if __name__ == "__main__":
    main()
