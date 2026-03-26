#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试灵芽AI图片生成API - 直接HTTP调用
"""

import requests
import json
import os
import time

# API配置
API_KEY = "sk-VSGOymC35G1R2MossTYJX744VjNwKEsIxg65K77vbtZM6l46"
BASE_URL = "https://api.lingyaai.cn"

def test_image_generation_dalle():
    """测试使用DALL-E模型生成图片"""

    # 第1张图片的提示词（简化版用于测试）
    prompt = """
Cream-style modern minimalist 3D render, viewing the entire house from the entrance door, isometric 45-degree view, photorealistic rendering, 8K resolution

View position: Standing inside the entrance door, looking forward into the interior space

Front: Corridor (about 1.2m wide)
- Floor: Light gray matte tiles (800x800mm)
- Walls: Cream white latex paint (#FFF8E7)
- Ceiling: White flat ceiling
- Lighting: 3000K warm light downlights

Left side (west): Living room entrance
- Visible interior of living room (35.45 sqm, very large)
- South wall (near corridor): TV cabinet (3.0m long), white floating design
- Above TV cabinet: Projection screen (120 inches)
- Middle area: L-shaped sofa (3.2x2.0m), cream white fabric
- North wall: North balcony sliding door

Right side (east): Dining room (directly visible upon entering, 6.2 sqm, compact)
- Island (1.2x0.6m): White sintered stone top
- Dining table (1.4x0.8m): Light oak solid wood
- Further inside dining room: Kitchen entrance (in depth, not directly next to door)

Style and colors:
- Main tone: Cream white (#FFF8E7), 70%
- Accent color: Light oak (#D4B996), 20%
- Emphasis color: Black/dark gray, 10%
- Style: Modern minimalist cream style, warm and healing

Technical requirements:
- Isometric view from top at 45 degrees
- Strong 3D effect, clear spatial hierarchy
- Photorealistic rendering, 8K resolution
- Realistic materials and lighting/shadows
- Accurate colors (cream white #FFF8E7 as main tone)
"""

    print("=" * 80)
    print("测试灵芽AI图片生成API - DALL-E 3")
    print("=" * 80)
    print(f"\nAPI地址: {BASE_URL}")
    print(f"API密钥: {API_KEY[:20]}...")
    print(f"\n提示词长度: {len(prompt)} 字符")

    # 尝试不同的endpoint
    endpoints = [
        f"{BASE_URL}/v1/images/generations",
        f"{BASE_URL}/v1/chat/completions",
    ]

    for endpoint in endpoints:
        print("\n" + "=" * 80)
        print(f"尝试Endpoint: {endpoint}")
        print("=" * 80)

        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }

        # DALL-E格式
        if "/images/generations" in endpoint:
            data = {
                "model": "dall-e-3",
                "prompt": prompt,
                "n": 1,
                "size": "1024x1024"
            }
        # Chat格式（使用图片生成模型）
        else:
            data = {
                "model": "gpt-image-1",
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "max_tokens": 1000
            }

        try:
            print(f"\n发送请求...")
            print(f"模型: {data.get('model', 'unknown')}")

            start_time = time.time()
            response = requests.post(endpoint, headers=headers, json=data, timeout=120)
            end_time = time.time()
            elapsed_time = end_time - start_time

            print(f"\n响应状态码: {response.status_code}")
            print(f"响应时间: {elapsed_time:.2f}秒")
            print(f"响应头: {dict(response.headers)}")

            if response.status_code == 200:
                try:
                    result = response.json()
                    print(f"\n响应JSON:\n{json.dumps(result, indent=2, ensure_ascii=False)}")

                    # 尝试提取图片URL
                    if 'data' in result and len(result['data']) > 0:
                        if 'url' in result['data'][0]:
                            image_url = result['data'][0]['url']
                            print(f"\n[SUCCESS] 图片生成成功！")
                            print(f"图片URL: {image_url}")

                            # 保存信息
                            output_dir = "D:\\your-mcp-proxy\\AITY_VIP\\home-decoration\\screenshots\\3D效果图"
                            os.makedirs(output_dir, exist_ok=True)

                            info_file = os.path.join(output_dir, "API测试成功.txt")
                            with open(info_file, 'w', encoding='utf-8') as f:
                                f.write(f"Endpoint: {endpoint}\n")
                                f.write(f"模型: {data.get('model')}\n")
                                f.write(f"耗时: {elapsed_time:.2f}秒\n")
                                f.write(f"图片URL: {image_url}\n")
                                f.write(f"\n提示词:\n{prompt}\n")
                            print(f"信息已保存到: {info_file}")

                            return image_url

                except json.JSONDecodeError as e:
                    print(f"\nJSON解析错误: {e}")
                    print(f"响应内容:\n{response.text[:500]}")

            elif response.status_code == 401:
                print(f"\n[ERROR] 认证失败！API密钥可能无效")
                print(f"响应内容: {response.text}")

            elif response.status_code == 400:
                print(f"\n[ERROR] 请求错误！")
                print(f"响应内容:\n{response.text}")

            elif response.status_code == 404:
                print(f"\n[ERROR] Endpoint不存在！")
                print(f"响应内容: {response.text}")

            else:
                print(f"\n[ERROR] 请求失败！")
                print(f"响应内容:\n{response.text[:500]}")

        except requests.exceptions.Timeout:
            print(f"\n[ERROR] 请求超时（120秒）")

        except Exception as e:
            print(f"\n[ERROR] 发生错误: {e}")
            import traceback
            traceback.print_exc()

    print("\n" + "=" * 80)
    print("所有Endpoint尝试完成")
    print("=" * 80)
    return None


def test_available_image_models():
    """测试可用的图片生成模型"""
    print("\n" + "=" * 80)
    print("测试可用的图片生成模型")
    print("=" * 80)

    image_models = [
        "gpt-image-1",
        "gpt-image-1.5",
        "qwen-image-max",
        "z-image-turbo",
    ]

    simple_prompt = "A simple cream-colored living room with a sofa, modern minimalist style"

    for model in image_models:
        print(f"\n测试模型: {model}")
        print("-" * 40)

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
                    "content": simple_prompt
                }
            ],
            "max_tokens": 1000
        }

        try:
            response = requests.post(endpoint, headers=headers, json=data, timeout=60)

            if response.status_code == 200:
                print(f"[OK] {model} 可用")
                result = response.json()
                # 检查是否包含图片URL
                if 'choices' in result and len(result['choices']) > 0:
                    content = result['choices'][0].get('message', {}).get('content', '')
                    if 'http' in content and ('png' in content or 'jpg' in content):
                        print(f"   包含图片URL")
            else:
                print(f"[FAIL] {model} 不可用 (状态码: {response.status_code})")

        except Exception as e:
            print(f"[ERROR] {model} 错误: {e}")

        time.sleep(1)  # 避免请求过快


def main():
    """主函数"""
    print("\n" + "=" * 80)
    print("灵芽AI图片生成API测试程序")
    print("=" * 80)

    # 先测试可用模型
    test_available_image_models()

    # 测试图片生成
    print("\n\n开始测试图片生成功能...")
    test_image_generation_dalle()

    print("\n" + "=" * 80)
    print("测试完成！")
    print("=" * 80)


if __name__ == "__main__":
    main()
