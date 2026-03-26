#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成前3张关键图片进行测试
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
OUTPUT_DIR = "D:\\your-mcp-proxy\\AITY_VIP\\home-decoration\\screenshots\\3D效果图"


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
    """主函数：生成前3张关键图片"""

    print("\n" + "=" * 80)
    print("生成前3张关键图片 - 测试脚本")
    print("=" * 80)
    print(f"\n输出目录: {OUTPUT_DIR}")
    print(f"API地址: {BASE_URL}")
    print(f"使用模型: gpt-image-1")

    # 确保输出目录存在
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # 第1张：01-入户门看全屋
    prompt1 = """
奶油风现代简约3D效果图，从入户门看全屋，俯视斜45度视角，照片级真实渲染，8K分辨率

视角位置：站在入户门内，向前看室内空间

正前方：走廊（约1.2m宽）
- 地面：浅灰色哑光地砖（800×800mm）
- 墙面：奶油白色乳胶漆（#FFF8E7）
- 吊顶：白色平顶
- 照明：3000K暖光筒灯

左手边（西侧）：客厅入口
- 可见客厅内部（35.45㎡，非常大）
- 南墙（靠近走廊）：电视柜（3.0m长），白色悬浮设计
- 电视柜上方：投影幕布（120寸，已购极米H3S投影仪）
- 中间区域：L型沙发（3.2×2.0m），米白色布艺，靠西北墙角
- 茶几：圆形（直径1m），岩板台面+原木色底座
- 北墙：北阳台推拉门（玻璃门，可见北阳台绿植）
- 墙面：奶油白色乳胶漆
- 地面：浅灰色哑光地砖
- 照明：筒灯4盏，3000K暖光

右手边（东侧）：餐厅（进门直接可见，6.2㎡，紧凑）
- 可见餐厅内部
- 岛台（1.2×0.6m）：白色岩板台面+奶油色柜体，带收纳抽屉
- 餐桌（1.4×0.8m）：原木色实木贴皮
- 餐椅：4-6把，奶油色/浅灰色布艺
- 餐厅往里走：厨房入口（在深处，不直接在门边）
- 墙面：奶油白色乳胶漆
- 地面：浅灰色哑光地砖
- 照明：岛台吊灯1盏，筒灯3-4盏，3000K暖光

重要空间关系：
- 左侧是客厅（西侧，北侧）
- 右侧是餐厅（东侧，南侧）
- 餐厅往里走才是厨房（不直接在入户门旁边）
- 厨房朝南（重要！）
- 走廊连接客厅和餐厅

细节强调：
- 客厅非常大（35.45㎡），宽敞明亮
- 餐厅紧凑实用（6.2㎡），岛台+餐桌布局
- 电视墙在客厅南墙，靠近入户门（关键修正！）
- 沙发在客厅中间/北侧，靠近北阳台
- L型沙发靠西北墙角摆放
- 投影幕布在南墙，靠近走廊可见

空间层次：
- 第1层：入户门区域
- 第2层：走廊（约1.2m宽）
- 第3层：左侧客厅入口（可见电视柜、投影幕布、沙发）
- 第4层：右侧餐厅入口（可见岛台、餐桌）
- 第5层：更深处（卧室区域的门）

材质细节：
- 墙面：奶油白色乳胶漆（#FFF8E7），低饱和度
- 客餐厅地面：800×800mm浅灰色哑光地砖
- 吊顶：白色平顶
- 柜体：奶油色模压板 + 局部木纹点缀
- 五金：浅金色/哑光黑色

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
- "入户门看全屋 - 左侧客厅（35.45㎡），右侧餐厅（6.2㎡）"
- "电视墙在南墙，靠近入户门"
- "餐厅往里走才是厨房，厨房朝南"

技术要求：
- 俯视斜45度视角（Isometric View）
- 强烈3D效果，空间层次分明
- 照片级真实渲染，8K分辨率
- 真实材质和光影
- 清晰展示入户门→走廊→客厅/餐厅的空间关系
- 色彩准确（奶油白色#FFF8E7为主色调）
- 避免过于简约，细节丰富
"""

    # 第2张：02-走廊看客餐厅
    prompt2 = """
奶油风现代简约3D效果图，从走廊看客厅和餐厅，俯视斜45度视角，照片级真实渲染，8K分辨率

视角位置：站在走廊中央，左右转动看客厅和餐厅

走廊（约1.2m宽）：
- 地面：浅灰色哑光地砖（800×800mm）
- 墙面：奶油白色乳胶漆（#FFF8E7）
- 吊顶：白色平顶
- 照明：3000K暖光筒灯

左手边（西侧）：客厅（北侧，35.45㎡，非常大）
- 南墙（靠近走廊）：电视柜（3.0m长），白色悬浮设计
- 电视柜上方：投影幕布（120寸）
- 中间区域：L型沙发（3.2×2.0m），米白色布艺，靠西北墙角
- 茶几：圆形（直径1m），岩板台面+原木色底座
- 北墙：北阳台推拉门（玻璃门，可见绿植）
- 墙面：奶油白色乳胶漆
- 地面：浅灰色哑光地砖
- 照明：筒灯4盏，3000K暖光

右手边（东侧）：餐厅（南侧，6.2㎡，紧凑）
- 岛台（1.2×0.6m）：白色岩板台面+奶油色柜体
- 餐桌（1.4×0.8m）：原木色实木贴皮
- 餐椅：4-6把，奶油色/浅灰色布艺
- 餐厅深处：厨房入口（可见U型橱柜）
- 餐边柜（2.4m高）：到顶设计，奶油色模压板
- 墙面：奶油白色乳胶漆
- 地面：浅灰色哑光地砖
- 照明：岛台吊灯1盏，筒灯3-4盏，3000K暖光

空间关系：
- 左侧：客厅（西侧，北侧），宽敞明亮
- 右侧：餐厅（东侧，南侧），紧凑实用
- 走廊连接客餐厅
- 餐厅往里走才是厨房（朝南）

对比展示：
- 客厅：35.45㎡（非常大） vs 餐厅：6.2㎡（紧凑）
- 客厅在南侧 vs 餐厅在北侧
- 客厅电视墙靠近走廊 vs 餐厅岛台靠近走廊

材质与色调：
- 主色调：奶油白色（#FFF8E7），70%
- 点缀色：浅橡木色（#D4B996），20%
- 强调色：黑色/深灰，10%

重要标注：
- "走廊看客餐厅 - 左侧客厅（35.45㎡），右侧餐厅（6.2㎡）"
- "电视墙在南墙，靠近走廊"
- "餐厅往里走才是厨房，厨房朝南"

技术要求：
- 俯视斜45度视角
- 同时展示左右客餐厅
- 强烈3D效果，空间层次分明
- 照片级真实渲染，8K分辨率
- 清晰展示走廊连接客餐厅的关系
- 色彩准确
"""

    # 第3张：17-南北双阳台
    prompt3 = """
奶油风现代简约南北双阳台3D效果图，俯视斜45度视角，照片级真实渲染，8K分辨率

视角：高空俯视，展示南北双阳台位置关系，高度3m，俯视45度

北阳台（连客厅）：
- 位置：客厅北侧，与客厅相连
- 朝向：北向
- 尺寸：2.373m × 2.774m
- 面积：2.27㎡
- 功能：纯休闲型，纳入客厅
- 设施细节：
  - 绿植区：多盆绿植（龟背竹、琴叶榕、绿萝等），花盆白色或灰色陶瓷
  - 休闲椅：1-2把，藤编或布艺，米白色或浅灰色
  - 边桌：1个，放茶杯、书籍
  - 状态：悠闲氛围，生活化
- 地面：浅灰色地砖（与客厅同材质，800×800mm）
- 与客厅连接：推拉门打开，融为一体
- 窗户：落地窗，自然光充足
- 窗帘：双层（纱帘+布帘），奶油白色，微微拉开
- 光照：自然光充足，明亮
- 标注文字："北阳台 - 休闲区，纳入客厅，2.27㎡"

南阳台（连厨房）：
- 位置：厨房南侧，与厨房相连
- 朝向：南向（朝南，重要！）
- 尺寸：5.397m × 1.469m（长条形阳台）
- 面积：7.93㎡（比估算大2倍，非常实用！）
- 功能：生活服务型，洗衣晾晒
- 设施细节：
  - 洗衣机：滚筒式，白色，可见操作面板
  - 烘干机：洗衣机旁，白色，空间充足（阳台大）
  - 小型洗手池：角落，白色陶瓷，便于手洗小件
  - 晾晒架：天花板挂式，可升降，有或没有衣物
  - 收纳柜：侧墙，奶油色，囤货、清洁工具收纳
  - 晾衣杆：备用，可见
- 地面：防滑瓷砖，浅灰色，与厨房同材质
- 与厨房连接：门洞或开敞式，无门，方便进出
- 窗户：南墙窗户，朝南，自然光充足
- 光照：南向自然光，非常明亮
- 标注文字："南阳台 - 生活服务，洗衣晾晒，7.93㎡（朝南）"

客厅和餐厅（中间区域，背景）：
- 客厅（北侧）：非常宽敞（35.45㎡）
  - L型沙发（3.2×2.0m），米白色
  - 电视柜（3.0m长）
  - 圆形茶几（直径1m）
  - 投影幕布（120寸）
  - 北阳台推拉门（可见）
- 餐厅（南侧）：紧凑实用（6.2㎡）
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
- 北阳台地面：浅灰色地砖（与客厅同）
- 南阳台地面：防滑瓷砖
- 吊顶：白色平顶
- 照明：3000K暖光，筒灯

光照与氛围：
- 北阳台：北侧自然光，柔和明亮
- 南阳台：南侧自然光，非常明亮（朝南优势）
- 客厅：天花板筒灯（4盏），3000K暖光
- 餐厅：岛台吊灯（1盏），筒灯（3-4盏），3000K暖光
- 整体光照：明亮舒适，南北通透
- 阴影：真实

风格与色调：
- 主色调：奶油白色（#FFF8E7），低饱和度
- 点缀色：浅橡木色、浅灰色
- 强调色：黑色/深灰
- 风格：现代简约奶油风，温馨舒适
- 质感：照片级真实

重要标注：
- 北阳台连客厅（北侧），休闲型，2.27㎡
- 南阳台连厨房（南侧），生活服务型，7.93㎡，非常实用
- 南北通透布局
- 厨房朝南
- 南阳台朝南（重点强调！）
- 客厅非常宽敞（35.45㎡）
- 餐厅紧凑实用（6.2㎡）

对比展示：
- 北阳台：2.27㎡ vs 南阳台：7.93㎡（南阳台大3.5倍）
- 北阳台：休闲型 vs 南阳台：生活服务型
- 北阳台：北侧 vs 南阳台：朝南（南阳台采光更好）

技术要求：
- 俯视斜45度视角（Isometric View）
- 高空俯视，同时展示南北双阳台
- 强烈3D效果，空间层次分明
- 照片级真实渲染，8K分辨率
- 真实材质和光影
- 高细节（绿植叶片、洗衣机面板、窗帘质感）
- 清晰展示南北双阳台的位置关系和功能差异
- 色彩准确（奶油白色#FFF8E7为主色调）
"""

    # 生成3张图片
    images = [
        (prompt1, "01-入户门看全屋"),
        (prompt2, "02-走廊看客餐厅"),
        (prompt3, "17-南北双阳台"),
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
    print("下一步建议：")
    print("=" * 80)
    print("\n1. 查看生成的3张图片，检查：")
    print("   ✓ 房间位置关系是否正确")
    print("   ✓ 电视墙是否在南墙（靠近入户门）")
    print("   ✓ 餐厅是否进门直接可见")
    print("   ✓ 厨房是否在餐厅深处")
    print("   ✓ 南阳台是否朝南且比北阳台大")
    print("\n2. 如果满意，可以运行批量生成脚本生成剩余14张图片")
    print("\n3. 如果不满意，请告诉我需要调整的地方，我会修改提示词")

    print("\n" + "=" * 80)


if __name__ == "__main__":
    main()
