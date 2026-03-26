#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试灵芽AI图片生成API
"""

import openai
import requests
import json
import os
import time

# API配置
API_KEY = "sk-VSGOymC35G1R2MossTYJX744VjNwKEsIxg65K77vbtZM6l46"
BASE_URL = "https://api.lingyaai.cn"

# 配置OpenAI客户端
client = openai.OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL
)

def test_image_generation():
    """测试图片生成功能"""

    # 第1张图片的提示词（简化版用于测试）
    prompt = """
奶油风现代简约3D效果图，从入户门看全屋，俯视斜45度视角，照片级真实渲染，8K分辨率

视角位置：站在入户门内，向前看室内空间

正前方：走廊（约1.2m宽）
- 地面：浅灰色哑光地砖
- 墙面：奶油白色乳胶漆（#FFF8E7）

左手边（西侧）：客厅入口
- 可见客厅内部（35.45㎡，非常大）
- 南墙（靠近走廊）：电视柜（3.0m长），白色悬浮设计
- 电视柜上方：投影幕布（120寸）
- 中间区域：L型沙发（3.2×2.0m），米白色布艺
- 北墙：北阳台推拉门

右手边（东侧）：餐厅（进门直接可见，6.2㎡，紧凑）
- 岛台（1.2×0.6m）：白色岩板台面
- 餐桌（1.4×0.8m）：原木色实木
- 餐厅往里走：厨房入口（在深处，不直接在门边）

风格与色调：
- 主色调：奶油白色（#FFF8E7），70%
- 点缀色：浅橡木色（#D4B996），20%
- 强调色：黑色/深灰，10%
- 风格：现代简约奶油风，温馨治愈

技术要求：
- 俯视斜45度视角（Isometric View）
- 强烈3D效果，空间层次分明
- 照片级真实渲染，8K分辨率
- 真实材质和光影
- 色彩准确（奶油白色#FFF8E7为主色调）
"""

    print("=" * 80)
    print("开始测试灵芽AI图片生成API")
    print("=" * 80)
    print(f"\nAPI地址: {BASE_URL}")
    print(f"API密钥: {API_KEY[:20]}...")
    print(f"\n提示词长度: {len(prompt)} 字符")
    print(f"提示词预览:\n{prompt[:200]}...")
    print("\n" + "=" * 80)

    try:
        print("\n[1/3] 正在调用图片生成API...")
        print("模型: dall-e-3")
        print("图片尺寸: 1024x1024")

        start_time = time.time()

        # 调用图片生成API
        response = client.images.generate(
            model="dall-e-3",
            prompt=prompt,
            size="1024x1024",
            quality="standard",
            n=1,
        )

        end_time = time.time()
        elapsed_time = end_time - start_time

        print(f"\n[2/3] API调用成功！耗时: {elapsed_time:.2f}秒")
        print(f"响应数据类型: {type(response)}")

        # 获取图片URL
        if hasattr(response, 'data') and len(response.data) > 0:
            image_url = response.data[0].url
            revised_prompt = response.data[0].revised_prompt if hasattr(response.data[0], 'revised_prompt') else None

            print(f"\n[3/3] 图片生成成功！")
            print(f"\n图片URL: {image_url}")

            if revised_prompt:
                print(f"\n修订后的提示词:\n{revised_prompt}")

            # 保存图片信息到文件
            output_dir = "D:\\your-mcp-proxy\\AITY_VIP\\home-decoration\\screenshots\\3D效果图"
            os.makedirs(output_dir, exist_ok=True)

            info_file = os.path.join(output_dir, "01-测试图片信息.txt")
            with open(info_file, 'w', encoding='utf-8') as f:
                f.write(f"生成时间: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"耗时: {elapsed_time:.2f}秒\n")
                f.write(f"模型: dall-e-3\n")
                f.write(f"尺寸: 1024x1024\n")
                f.write(f"\n原始提示词:\n{prompt}\n")
                if revised_prompt:
                    f.write(f"\n修订后的提示词:\n{revised_prompt}\n")
                f.write(f"\n图片URL: {image_url}\n")

            print(f"\n图片信息已保存到: {info_file}")

            # 尝试下载图片
            print(f"\n正在下载图片...")
            img_response = requests.get(image_url, stream=True)
            if img_response.status_code == 200:
                img_path = os.path.join(output_dir, "01-测试-入户门看全屋.png")
                with open(img_path, 'wb') as f:
                    for chunk in img_response.iter_content(1024):
                        f.write(chunk)
                print(f"图片已保存到: {img_path}")
            else:
                print(f"下载失败，状态码: {img_response.status_code}")
                print("请手动下载图片:")
                print(image_url)

            return image_url
        else:
            print("\n错误：响应中没有图片数据")
            print(f"响应内容: {response}")
            return None

    except openai.APIError as e:
        print(f"\nAPI错误: {e}")
        print(f"错误类型: {type(e)}")
        return None

    except Exception as e:
        print(f"\n未知错误: {e}")
        print(f"错误类型: {type(e)}")
        import traceback
        traceback.print_exc()
        return None


def test_model_list():
    """测试获取模型列表"""
    print("\n" + "=" * 80)
    print("测试：获取支持的模型列表")
    print("=" * 80)

    try:
        url = f"{BASE_URL}/v1/models"
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }

        response = requests.get(url, headers=headers)

        if response.status_code == 200:
            models = response.json()
            print(f"\n支持的模型总数: {len(models.get('data', []))}")

            # 显示图片生成相关模型
            print("\n图片生成相关模型:")
            for model in models.get('data', []):
                model_id = model.get('id', '')
                if 'image' in model_id.lower() or 'dall' in model_id.lower():
                    print(f"  - {model_id}")

            return models
        else:
            print(f"请求失败，状态码: {response.status_code}")
            print(f"响应内容: {response.text}")
            return None

    except Exception as e:
        print(f"错误: {e}")
        return None


def main():
    """主函数"""
    print("\n" + "=" * 80)
    print("灵芽AI API测试程序")
    print("=" * 80)

    # 先测试获取模型列表
    test_model_list()

    # 直接测试图片生成
    print("\n开始测试图片生成...")
    test_image_generation()

    print("\n" + "=" * 80)
    print("测试完成！")
    print("=" * 80)


if __name__ == "__main__":
    main()
