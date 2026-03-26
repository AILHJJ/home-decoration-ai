"""
即梦AI视频生成测试脚本（使用项目真实API密钥）
模型：即梦AI-视频生成3.0Pro 1080P
平台：火山引擎（字节跳动）

使用方法：
1. 安装依赖：pip install requests
2. 运行：python test_jimeng_video_with_key.py
"""

import requests
import json
import time

# 从项目数据库获取的火山引擎API密钥
API_KEY = "d2d9a61f-6c5a-4f48-a7e7-364c430b0219"  # 火山引擎API Key
BASE_URL = "https://ark.cn-beijing.volces.com/api/v3"  # 火山引擎API Endpoint

# 即梦AI视频生成API
# 注意：即梦AI的视频生成API可能需要不同的endpoint
VIDEO_GEN_ENDPOINT = "https://ark.cn-beijing.volces.com/api/v3/videos/generations"  # 可能的视频生成endpoint

def print_banner():
    """打印横幅"""
    print("=" * 70)
    print("即梦AI视频生成测试 - 使用项目API密钥")
    print("API Key:", API_KEY[:20] + "...")
    print("=" * 70)
    print()

def test_video_generation_v1():
    """方法1: 尝试使用火山引擎Ark API的视频生成接口"""

    print("📝 测试方法1: 火山引擎Ark API - 视频生成")
    print("-" * 70)

    # 构造请求头
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    # 构造请求体（参考火山引擎文档）
    payload = {
        "model": "jimeng-video-v3",  # 即梦AI视频生成模型
        "prompt": """
奶油风客厅，从北阳台看向客厅
L型沙发，米白色棉麻布艺
圆形茶几，奶油色
灯光：3000K暖白光
色调：奶油白色，低饱和度
风格：现代简约，照片级真实感
时长：5秒
        """.strip(),
        "resolution": "1080P",
        "duration": 5,
        "fps": 30
    }

    try:
        print("📡 发送请求...")
        response = requests.post(
            VIDEO_GEN_ENDPOINT,
            headers=headers,
            json=payload,
            timeout=30
        )

        print(f"📊 HTTP状态码: {response.status_code}")
        print(f"📋 响应内容:")

        try:
            result = response.json()
            print(json.dumps(result, indent=2, ensure_ascii=False))

            if response.status_code == 200:
                print("\n✅ 视频生成任务提交成功！")

                # 检查是否有task_id
                if "id" in result:
                    task_id = result["id"]
                    print(f"🆔 任务ID: {task_id}")
                    return task_id
                elif "task_id" in result:
                    task_id = result["task_id"]
                    print(f"🆔 任务ID: {task_id}")
                    return task_id
                elif "data" in result and "task_id" in result["data"]:
                    task_id = result["data"]["task_id"]
                    print(f"🆔 任务ID: {task_id}")
                    return task_id
                else:
                    print("⚠️  响应中没有找到任务ID，可能需要直接返回视频")
                    # 检查是否有视频URL
                    if "video_url" in result:
                        print(f"🔗 视频URL: {result['video_url']}")
                        return result["video_url"]
                    elif "data" in result and "video_url" in result["data"]:
                        print(f"🔗 视频URL: {result['data']['video_url']}")
                        return result["data"]["video_url"]
            else:
                print(f"\n❌ 请求失败")

        except ValueError:
            print(f"📋 响应文本:")
            print(response.text)

    except Exception as e:
        print(f"❌ 发生错误: {str(e)}")
        import traceback
        traceback.print_exc()

    return None

def test_video_generation_v2():
    """方法2: 尝试使用即梦AI的专用接口"""

    print("\n📝 测试方法2: 即梦AI专用接口")
    print("-" * 70)

    # 即梦AI可能有自己的endpoint
    jimeng_endpoints = [
        "https://jimeng.jianying.com/api/v1/video/generate",
        "https://openspeech.bytedance.com/api/v1/vc/generate",
        "https://visual.volces.com/api/v1/videos/generate"
    ]

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "prompt": "奶油风客厅，L型沙发，米白色，温馨舒适",
        "resolution": "1080P",
        "duration": 5
    }

    for endpoint in jimeng_endpoints:
        try:
            print(f"\n📡 尝试endpoint: {endpoint}")
            response = requests.post(
                endpoint,
                headers=headers,
                json=payload,
                timeout=15
            )

            print(f"📊 状态码: {response.status_code}")

            if response.status_code == 200:
                print("✅ 成功！")
                print(f"📋 响应: {response.text[:500]}")
                return response.json()
            else:
                print(f"❌ 失败: {response.text[:200]}")

        except Exception as e:
            print(f"⚠️  错误: {str(e)}")

    return None

def check_documentation():
    """输出火山引擎视频生成的API文档信息"""

    print("\n" + "=" * 70)
    print("📚 火山引擎视频生成API文档")
    print("=" * 70)

    print("""
根据即梦AI（字节跳动火山引擎）的文档，视频生成API可能如下：

**API Endpoint:**
https://ark.cn-beijing.volces.com/api/v3/videos/generations

**请求格式:**
POST /api/v3/videos/generations
Authorization: Bearer {API_KEY}
Content-Type: application/json

**请求体:**
{
  "model": "jimeng-video-3.0-pro",
  "prompt": "视频生成提示词",
  "resolution": "1080P",
  "duration": 5,
  "fps": 30
}

**注意事项:**
1. 即梦AI的视频生成API可能与文本生成API不同
2. 可能需要不同的endpoint或参数
3. 建议查看官方文档获取准确的API信息

**官方文档:**
- 火山引擎: https://www.volcengine.com/docs/
- 即梦AI: https://jimeng.jianying.com/

**备选方案:**
如果视频生成API不可用，可以考虑：
1. 使用Runway ML、Pika Labs等第三方视频生成工具
2. 使用开源模型（如Stable Video Diffusion）
3. 使用图片+运镜模拟视频效果
    """)

def main():
    """主测试函数"""

    print_banner()

    # 显示找到的配置信息
    print("🔑 项目中找到的火山引擎配置:")
    print(f"   API Key: {API_KEY}")
    print(f"   Base URL: {BASE_URL}")
    print()

    # 测试方法1: Ark API
    result1 = test_video_generation_v1()

    if not result1:
        # 测试方法2: 即梦AI专用接口
        result2 = test_video_generation_v2()

    # 显示文档信息
    check_documentation()

    print("\n" + "=" * 70)
    print("📝 测试总结")
    print("=" * 70)
    print("""
如果上述方法都失败，可能的原因：
1. 即梦AI的视频生成API endpoint与文本生成不同
2. 需要特殊的模型名称或参数
3. 需要在火山引擎控制台单独开通视频生成服务

建议：
1. 查看火山引擎控制台的文档中心
2. 搜索"即梦AI 视频生成 API"
3. 或使用即梦AI的Web界面直接生成视频
    """)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️ 用户中断")
    except Exception as e:
        print(f"\n\n❌ 发生未预期的错误：{str(e)}")
        import traceback
        traceback.print_exc()
