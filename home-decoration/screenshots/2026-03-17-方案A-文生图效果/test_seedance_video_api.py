"""
测试Seedance视频生成API - 火山引擎方舟平台
根据官方文档，使用正确的endpoint和参数格式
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

def test_seedance_video_generation():
    """测试Seedance视频生成API"""

    print("=" * 70)
    print("测试Seedance视频生成API")
    print("=" * 70)
    print()

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    # 简化的客厅视频提示词（用于测试）
    test_prompt = """
    奶油风客厅视频，镜头从北阳台缓慢推进
    L型沙发（米白色），圆形茶几（奶油色）
    电视柜（奶油白色），落地灯（暖光）
    灯光温馨，色调奶油白色
    风格：现代简约奶油风
    时长：5秒，分辨率：1080P
    """.strip()

    # 根据官方文档的参数格式构建请求
    payload = {
        "model": "doubao-seedance-1-0-lite-i2v-250428",  # Seedance视频生成模型
        "input": {
            "prompt": test_prompt,
            "video_duration": 5,  # 视频时长（秒）
            "resolution": "1080P"
        },
        "parameters": {
            "seed": 42  # 可选：随机种子
        }
    }

    print(f"📡 发送请求到: {BASE_URL}/contents/generations/tasks")
    print(f"📝 模型: {payload['model']}")
    print(f"⏱️  时长: {payload['input']['video_duration']}秒")
    print(f"📊 分辨率: {payload['input']['resolution']}")
    print()
    print("提示词预览:")
    print(test_prompt[:200] + "...")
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
                print()
                print("⏳ 后续步骤:")
                print("   1. 保存任务ID")
                print("   2. 使用查询API检查进度")
                print("   3. 等待任务完成后获取视频URL")
                return task_id
            else:
                print("⚠️  响应中没有找到任务ID")
                return None

        elif response.status_code == 401:
            print("❌ 认证失败（API密钥无效或无权限）")
            print("💡 建议: 检查API密钥是否正确")
            return None

        elif response.status_code == 400:
            print("❌ 参数错误")
            print("响应详情:")
            print(response.text[:500])
            print()
            print("💡 可能的原因:")
            print("   1. 模型名称不正确")
            print("   2. 参数格式不符合要求")
            print("   3. 缺少必需参数")
            return None

        elif response.status_code == 404:
            print("❌ 接口不存在")
            print("💡 可能需要:")
            print("   1. 开通视频生成服务")
            print("   2. 使用不同的endpoint")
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

def test_different_models():
    """测试不同的视频生成模型"""

    print("\n" + "=" * 70)
    print("测试不同的Seedance模型")
    print("=" * 70)
    print()

    # 可能的模型名称列表
    models = [
        "doubao-seedance-1-0-lite-i2v-250428",
        "doubao-seedance-1-0-pro-i2v-250428",
        "doubao-seedance-1-0-pro",
        "seedance-1.0-pro",
        "jimeng-video-3.0-pro"
    ]

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    simple_prompt = "奶油风客厅视频，5秒"

    for model in models:
        print(f"\n📝 测试模型: {model}")
        print("-" * 70)

        payload = {
            "model": model,
            "input": {
                "prompt": simple_prompt,
                "video_duration": 5
            }
        }

        try:
            response = requests.post(
                f"{BASE_URL}/contents/generations/tasks",
                headers=headers,
                json=payload,
                timeout=30
            )

            print(f"   状态码: {response.status_code}")

            if response.status_code == 200:
                print(f"   ✅ 该模型可用！")
                result = response.json()
                task_id = result.get("id") or result.get("task_id")
                if task_id:
                    print(f"   🆔 任务ID: {task_id}")
                return model  # 找到可用模型就返回
            elif response.status_code == 401:
                print(f"   ❌ 认证失败")
                break
            elif response.status_code == 400:
                print(f"   ⚠️  参数错误（可能该模型不可用或参数不对）")
            elif response.status_code == 404:
                print(f"   ❌ 模型不存在")
            else:
                print(f"   ⚠️  {response.text[:100]}")

        except Exception as e:
            print(f"   ⚠️  错误: {str(e)[:100]}")

    return None

def main():
    """主函数"""

    print()
    print("█" * 70)
    print("█" + " " * 68 + "█")
    print("█" + "  Seedance视频生成API测试".center(66) + "█")
    print("█" + " " * 68 + "█")
    print("█" * 70)
    print()

    # 显示API配置
    print(f"🔑 API Key: {API_KEY[:20]}...")
    print(f"🌐 Base URL: {BASE_URL}")
    print()

    # 首先尝试一个简单的测试
    task_id = test_seedance_video_generation()

    if not task_id:
        print("\n" + "⚠️" * 35)
        print("\n初次测试失败，尝试不同的模型...\n")
        model = test_different_models()

        if model:
            print(f"\n✅ 找到可用模型: {model}")
            print(f"💡 建议: 使用该模型重新生成视频")
        else:
            print("\n❌ 所有模型测试均失败")
            print("\n💡 建议:")
            print("   1. 确认是否已开通视频生成服务")
            print("   2. 检查火山引擎控制台的服务状态")
            print("   3. 联系技术支持确认API权限")
            print("   4. 使用Web界面: https://jimeng.jianying.com/")
    else:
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

    print("\n" + "█" * 70)

if __name__ == "__main__":
    main()
