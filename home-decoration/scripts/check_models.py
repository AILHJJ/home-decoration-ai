#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
检查灵芽AI可用的图片生成模型
"""

import requests
import sys

# 修复Windows控制台编码问题
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

API_KEY = "sk-VSGOymC35G1R2MossTYJX744VjNwKEsIxg65K77vbtZM6l46"
BASE_URL = "https://api.lingyaai.cn/v1"

def check_available_models():
    """检查可用的模型列表"""

    print("=" * 80)
    print("检查灵芽AI可用的模型")
    print("=" * 80)

    try:
        url = f"{BASE_URL}/models"
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }

        response = requests.get(url, headers=headers)

        if response.status_code == 200:
            models = response.json()
            print(f"\n✅ 成功获取模型列表")
            print(f"支持的模型总数: {len(models.get('data', []))}")

            # 显示所有模型
            print("\n📋 所有可用模型:")
            for model in models.get('data', []):
                model_id = model.get('id', '')
                print(f"  - {model_id}")

            # 筛选图片生成相关模型
            print("\n🎨 图片生成相关模型:")
            image_models = []
            for model in models.get('data', []):
                model_id = model.get('id', '')
                if any(keyword in model_id.lower() for keyword in ['image', 'dall', 'flux', 'midjourney', 'stable', 'diffusion', 'sd']):
                    image_models.append(model_id)
                    print(f"  - {model_id}")

            if image_models:
                print(f"\n✅ 找到 {len(image_models)} 个图片生成模型")
                return image_models
            else:
                print("\n⚠️ 未找到明确的图片生成模型")
                print("建议尝试的模型名称:")
                print("  - dall-e-2")
                print("  - dall-e-3")
                print("  - flux")
                print("  - flux-pro")
                print("  - flux-schnell")
                return []

        else:
            print(f"❌ 请求失败，状态码: {response.status_code}")
            print(f"响应内容: {response.text}")
            return None

    except Exception as e:
        print(f"❌ 错误: {e}")
        import traceback
        traceback.print_exc()
        return None


if __name__ == "__main__":
    check_available_models()
