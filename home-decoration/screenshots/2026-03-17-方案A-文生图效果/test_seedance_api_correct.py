"""
测试Seedance视频生成API - 修正版
根据错误提示，使用content参数而不是input参数
"""

import requests
import json
import sys
import io

# 设置标准输出为UTF-8编码
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# API配置
API_KEY = "d2d9a61f-6c5a-4f48-a7e7-364c430b0219"
BASE_URL = "https://ark.cn-beijing.volces.com/api/v3"

def test_with_content_param():
    """测试使用content参数的请求格式"""

    print("=" * 70)
    print("测试Seedance API - 使用content参数")
    print("=" * 70)
    print()

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    # 简化的客厅视频提示词
    test_prompt = """
    奶油风客厅视频，镜头从北阳台缓慢推进
    L型沙发（米白色），圆形茶几（奶油色）
    电视柜（奶油白色），落地灯（暖光）
    灯光温馨，色调奶油白色
    风格：现代简约奶油风
    时长：5秒，分辨率：1080P
    """.strip()

    # 修正后的请求格式：使用content而不是input
    payload = {
        "model": "doubao-seedance-1-0-lite-i2v-250428",
        "content": {  # 改为content
            "prompt": test_prompt,
            "video_duration": 5,
            "resolution": "1080P"
        },
        "parameters": {
            "seed": 42
        }
    }

    print(f"📡 发送请求到: {BASE_URL}/contents/generations/tasks")
    print(f"📝 模型: {payload['model']}")
    print()
    print("请求结构:")
    print(json.dumps(payload, indent=2, ensure_ascii=False)[:500] + "...")
    print()
    print("-" * 70)

    try:
        response = requests.post(
            f"{BASE_URL}/contents/generations/tasks",
            headers=headers,
            json=payload,
            timeout=60
        )

        print(f"📊 HTTP状态码: {response.status_code}")
        print()

        if response.status_code == 200:
            result = response.json()
            print("✅ 成功！")
            print()
            print("响应内容:")
            print(json.dumps(result, indent=2, ensure_ascii=False))
            print()

            # 检查是否有任务ID
            task_id = (
                result.get("id") or
                result.get("task_id") or
                result.get("data", {}).get("task_id") or
                result.get("result", {}).get("task_id")
            )

            if task_id:
                print(f"🆔 任务ID: {task_id}")
                print(f"🔍 查询地址: {BASE_URL}/contents/generations/tasks/{task_id}")
                return task_id
            else:
                print("⚠️  响应中没有找到任务ID")
                return None

        elif response.status_code == 400:
            print("❌ 参数错误")
            print("响应详情:")
            print(response.text[:500])
            print()
            return None

        elif response.status_code == 401:
            print("❌ 认证失败")
            return None

        else:
            print(f"❌ 请求失败")
            print(f"响应: {response.text[:500]}")
            return None

    except Exception as e:
        print(f"❌ 发生错误: {str(e)}")
        import traceback
        traceback.print_exc()
        return None

def test_alternative_formats():
    """测试其他可能的请求格式"""

    print("\n" + "=" * 70)
    print("测试其他可能的请求格式")
    print("=" * 70)
    print()

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    test_prompt = "奶油风客厅视频，5秒"

    # 测试不同的参数结构
    test_cases = [
        {
            "name": "格式1: 直接在content中放prompt",
            "payload": {
                "model": "doubao-seedance-1-0-lite-i2v-250428",
                "content": {
                    "prompt": test_prompt,
                    "req_key": "1080P"  # 可能的分辨率参数名
                }
            }
        },
        {
            "name": "格式2: 使用req_key代替resolution",
            "payload": {
                "model": "doubao-seedance-1-0-lite-i2v-250428",
                "content": {
                    "prompt": test_prompt,
                    "video_duration": 5,
                    "req_key": "1080P"
                }
            }
        },
        {
            "name": "格式3: 扁平化结构（参考旧版API）",
            "payload": {
                "model": "doubao-seedance-1-0-lite-i2v-250428",
                "prompt": test_prompt,
                "req_key": "1080P",
                "seed": 42
            }
        }
    ]

    for test_case in test_cases:
        print(f"\n📝 {test_case['name']}")
        print("-" * 70)

        try:
            response = requests.post(
                f"{BASE_URL}/contents/generations/tasks",
                headers=headers,
                json=test_case['payload'],
                timeout=30
            )

            print(f"   状态码: {response.status_code}")

            if response.status_code == 200:
                print("   ✅ 成功！")
                result = response.json()
                print(f"   响应: {json.dumps(result, indent=2, ensure_ascii=False)[:300]}")
                return test_case['payload']  # 返回成功的格式
            elif response.status_code == 400:
                print(f"   ⚠️  参数错误")
                error_detail = response.text[:200]
                print(f"   错误: {error_detail}")
            elif response.status_code == 401:
                print(f"   ❌ 认证失败")
                break
            else:
                print(f"   ❌ 失败: {response.text[:150]}")

        except Exception as e:
            print(f"   ⚠️  错误: {str(e)[:100]}")

    return None

def main():
    """主函数"""

    print()
    print("█" * 70)
    print("█" + " " * 68 + "█")
    print("█" + "  Seedance API测试 - 修正版".center(66) + "█")
    print("█" + " " * 68 + "█")
    print("█" * 70)
    print()

    # 显示API配置
    print(f"🔑 API Key: {API_KEY[:20]}...")
    print(f"🌐 Base URL: {BASE_URL}")
    print()

    # 测试1: 使用content参数
    task_id = test_with_content_param()

    if task_id:
        print("\n" + "=" * 70)
        print("✅ API测试成功！")
        print("=" * 70)
        print(f"🆔 任务ID: {task_id}")
        print(f"🔍 查询API: GET {BASE_URL}/contents/generations/tasks/{task_id}")
        print()
        print("📝 下一步:")
        print("   1. 使用查询API检查任务状态")
        print("   2. 等待任务完成（可能需要3-10分钟）")
        print("   3. 从响应中获取视频下载链接")
    else:
        print("\n⚠️  content参数格式失败，尝试其他格式...")
        success_format = test_alternative_formats()

        if success_format:
            print("\n✅ 找到可用的请求格式！")
            print(f"格式: {json.dumps(success_format, indent=2, ensure_ascii=False)}")
        else:
            print("\n❌ 所有格式均失败")
            print("\n💡 建议:")
            print("   1. 检查火山引擎控制台，确认视频生成服务已开通")
            print("   2. 使用Web界面生成: https://jimeng.jianying.com/")
            print("   3. 参考《方案B-Web界面使用指南.md》")

    print("\n" + "█" * 70)

if __name__ == "__main__":
    main()
