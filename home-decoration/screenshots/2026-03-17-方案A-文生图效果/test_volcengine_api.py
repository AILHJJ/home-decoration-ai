"""
火山引擎视频生成API测试脚本
测试即梦AI的视频生成功能是否可用
"""

import requests
import json
import time
import sys
import io

# 设置标准输出为UTF-8编码
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# 从项目中获取的API密钥
API_KEY = "d2d9a61f-6c5a-4f48-a7e7-364c430b0219"
BASE_URL = "https://ark.cn-beijing.volces.com/api/v3"

def test_chat_completion():
    """测试1: 先测试文本生成API是否可用"""
    print("=" * 70)
    print("测试1: 火山引擎文本生成API（验证API密钥）")
    print("=" * 70)

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "doubao-1-5-pro-32k-250115",
        "messages": [
            {"role": "user", "content": "你好，请简短回复"}
        ],
        "max_tokens": 50
    }

    try:
        print("📡 发送请求...")
        response = requests.post(
            f"{BASE_URL}/chat/completions",
            headers=headers,
            json=payload,
            timeout=30
        )

        print(f"📊 HTTP状态码: {response.status_code}")

        if response.status_code == 200:
            result = response.json()
            print("✅ 文本生成API可用！")
            print(f"📝 AI回复: {result['choices'][0]['message']['content']}")
            return True
        else:
            print(f"❌ 请求失败")
            print(f"📋 响应: {response.text[:500]}")
            return False

    except Exception as e:
        print(f"❌ 发生错误: {str(e)}")
        return False

def test_video_generation():
    """测试2: 尝试视频生成API"""
    print("\n" + "=" * 70)
    print("测试2: 火山引擎视频生成API")
    print("=" * 70)

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    # 简化的客厅视频提示词
    prompt = """
奶油风客厅视频
L型沙发，米白色
圆形茶几，奶油色
灯光温馨
时长：5秒
    """.strip()

    # 尝试不同的endpoint和参数格式
    test_cases = [
        {
            "name": "Ark标准视频生成接口",
            "url": f"{BASE_URL}/videos/generations",
            "payload": {
                "model": "jimeng-video-3.0-pro",
                "prompt": prompt,
                "resolution": "1080P",
                "duration": 5,
                "fps": 30
            }
        },
        {
            "name": "字节跳动视觉服务",
            "url": "https://visual.volces.com/api/v1/videos/generate",
            "payload": {
                "prompt": prompt,
                "resolution": "1080P",
                "duration": 5
            }
        },
        {
            "name": "Ark创建任务接口",
            "url": f"{BASE_URL}/tasks",
            "payload": {
                "type": "video_generation",
                "prompt": prompt,
                "config": {
                    "resolution": "1080P",
                    "duration": 5
                }
            }
        }
    ]

    for test_case in test_cases:
        print(f"\n📝 测试: {test_case['name']}")
        print(f"   URL: {test_case['url']}")
        print("-" * 70)

        try:
            response = requests.post(
                test_case['url'],
                headers=headers,
                json=test_case['payload'],
                timeout=30
            )

            print(f"   状态码: {response.status_code}")

            if response.status_code == 200:
                print("   ✅ 成功！")
                result = response.json()
                print(f"   响应: {json.dumps(result, indent=2, ensure_ascii=False)[:500]}")
                return True
            elif response.status_code == 401:
                print("   ❌ 认证失败（API密钥错误或无权限）")
            elif response.status_code == 404:
                print("   ❌ 接口不存在（可能需要不同的endpoint）")
            elif response.status_code == 400:
                print(f"   ❌ 参数错误")
                print(f"   响应: {response.text[:200]}")
            else:
                print(f"   ❌ 失败")
                print(f"   响应: {response.text[:200]}")

        except Exception as e:
            print(f"   ⚠️  错误: {str(e)}")

    return False

def main():
    """主测试函数"""
    print("\n")
    print("█" * 70)
    print("█" + " " * 68 + "█")
    print("█" + "  火山引擎API测试 - 即梦AI视频生成".center(66) + "█")
    print("█" + " " * 68 + "█")
    print("█" * 70)
    print()

    # 显示API配置
    print(f"🔑 API Key: {API_KEY[:20]}...")
    print(f"🌐 Base URL: {BASE_URL}")
    print()

    # 测试1: 文本生成API
    chat_available = test_chat_completion()

    if chat_available:
        print("\n✅ API密钥有效，文本生成服务可用")

        # 测试2: 视频生成API
        video_available = test_video_generation()

        if video_available:
            print("\n🎉 视频生成API可用！可以批量生成视频")
        else:
            print("\n⚠️  视频生成API可能:")
            print("   1. 需要不同的endpoint")
            print("   2. 需要单独开通")
            print("   3. 暂时只支持Web界面")
            print("\n💡 建议: 使用即梦AI Web界面生成视频")
    else:
        print("\n❌ API密钥可能无效或已过期")
        print("💡 建议: 检查火山引擎控制台的API密钥")

    print("\n" + "█" * 70)
    print("测试完成！")
    print("█" * 70)

if __name__ == "__main__":
    main()
