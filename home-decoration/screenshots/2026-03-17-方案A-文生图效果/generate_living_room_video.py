"""
客厅详细视频生成脚本 - 即梦AI
根据详细提示词生成30-40秒的客厅空间视频

视频结构：
1. 全景（0-5秒）：从北阳台看向客厅
2. 沙发区域（5-15秒）：环绕拍摄
3. 电视墙（15-25秒）：推进特写
4. 窗帘与生活场景（25-35秒）：平移
5. 返回全景（35-40秒）：后退
"""

import requests
import json
import time
import sys
import io

# 设置标准输出为UTF-8编码
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# API配置
API_KEY = "d2d9a61f-6c5a-4f48-a7e7-364c430b0219"
BASE_URL = "https://ark.cn-beijing.volces.com/api/v3"

# 视频参数
VIDEO_CONFIG = {
    "resolution": "1080P",  # 或 "4K" 如果支持
    "duration": 40,  # 40秒（包含所有5个镜头）
    "fps": 30
}

# 客厅详细视频提示词（简化版，适合视频生成模型）
LIVING_ROOM_VIDEO_PROMPT = """
奶油风客厅空间详细视频，30-40秒

镜头1: 全景（0-5秒）
- 从北阳台缓慢推进进入客厅
- 展示完整空间布局
- L型沙发（米白色棉麻布艺，2800×1800mm）
- 圆形茶几（直径1000mm，奶油色）
- 电视柜（奶油白色，2400mm宽）
- 投影仪幕布预留位（100寸）
- 地毯（圆形，直径2000mm，浅灰色）
- 落地灯（3000K暖光）
- 窗帘（双层，奶油白色）

镜头2: 沙发区域细节（5-15秒）
- 环绕拍摄L型沙发
- 展示材质：棉麻布艺纹理、奶油色
- 抱枕：随意摆放，生活化
- 茶几：岩板桌面，遥控器、水杯、杂志
- 地毯：浅灰色羊毛，质感

镜头3: 电视背景墙（15-25秒）
- 推进至电视柜
- 奶油白色PET门板，极简拉手
- 投影仪幕布预留位（100寸）
- 电视背景墙灯带（3000K暖光，柔和洗墙）
- 绿植（龟背竹，电视柜旁）

镜头4: 窗帘与生活场景（25-35秒）
- 平移拍摄窗帘区域
- 双层窗帘（纱帘+布帘），奶油色
- 窗帘盒（白色，隐藏罗马杆）
- 自然光透过纱帘
- 生活物品：抱枕、茶几物品

镜头5: 返回全景（35-40秒）
- 缓慢后退
- 重新展示完整客厅

整体风格：
- 色调：奶油白色（#FFF8E7），低饱和度
- 灯光：3000K暖白光，温馨舒适
- 质感：照片级真实感，材质清晰
- 运镜：流畅缓慢，专业拍摄

时长：30-40秒
分辨率：1080P
帧率：30fps
""".strip()

def generate_video():
    """生成客厅详细视频"""

    print("=" * 70)
    print("🎬 客厅详细视频生成 - 即梦AI")
    print("=" * 70)
    print()
    print(f"📹 时长: 30-40秒")
    print(f"📊 分辨率: {VIDEO_CONFIG['resolution']}")
    print(f"🎞 帧率: {VIDEO_CONFIG['fps']}fps")
    print()
    print("🎬 视频结构:")
    print("   1. 全景（0-5秒）：从北阳台进入客厅")
    print("   2. 沙发区域（5-15秒）：环绕拍摄")
    print("   3. 电视墙（15-25秒）：推进特写")
    print("   4. 窗帘（25-35秒）：平移拍摄")
    print("   5. 返回全景（35-40秒）：后退")
    print()
    print("-" * 70)

    # 显示提示词预览
    print("📝 提示词预览（前500字）:")
    print(LIVING_ROOM_VIDEO_PROMPT[:500] + "...")
    print()
    print("-" * 70)

    # 尝试不同的endpoint
    endpoints = [
        {
            "name": "火山引擎Ark - 视频生成",
            "url": f"{BASE_URL}/videos/generations"
        },
        {
            "name": "字节跳动视觉服务",
            "url": "https://visual.volces.com/api/v1/videos/generate"
        },
        {
            "name": "即梦AI专用接口",
            "url": "https://jimeng.jianying.com/api/v1/video/generate"
        }
    ]

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "prompt": LIVING_ROOM_VIDEO_PROMPT,
        **VIDEO_CONFIG
    }

    for endpoint in endpoints:
        print(f"\n📡 尝试: {endpoint['name']}")
        print(f"   URL: {endpoint['url']}")

        try:
            response = requests.post(
                endpoint['url'],
                headers=headers,
                json=payload,
                timeout=60
            )

            print(f"   状态码: {response.status_code}")

            if response.status_code == 200:
                print("   ✅ 成功！")
                result = response.json()
                print(f"   响应: {json.dumps(result, indent=2, ensure_ascii=False)[:500]}")

                # 检查是否有任务ID
                task_id = (
                    result.get("id") or
                    result.get("task_id") or
                    result.get("data", {}).get("task_id")
                )

                if task_id:
                    print(f"\n   🆔 任务ID: {task_id}")
                    print(f"   ⏳ 请在火山引擎控制台查看进度")
                    print(f"   控制台: https://console.volcengine.com/")
                    return True
                else:
                    print("\n   ⚠️  可能直接返回视频")
                    return True

            elif response.status_code == 401:
                print("   ❌ 认证失败（API密钥无效）")
            elif response.status_code == 404:
                print("   ❌ 接口不存在")
            elif response.status_code == 400:
                print(f"   ❌ 参数错误")
                print(f"   响应: {response.text[:300]}")
            else:
                print(f"   ❌ 失败: {response.text[:200]}")

        except Exception as e:
            print(f"   ⚠️  错误: {str(e)}")

    return False

def web_interface_guide():
    """显示Web界面使用指南"""

    print("\n" + "=" * 70)
    print("🌐 使用即梦AI Web界面生成视频")
    print("=" * 70)
    print()

    print("步骤1: 访问即梦AI")
    print("   网址: https://jimeng.jianying.com/")
    print("   使用抖音账号或火山引擎账号登录")
    print()

    print("步骤2: 创建新视频")
    print("   点击'创建视频' → 选择'图生视频'")
    print()

    print("步骤3: 输入提示词")
    print("   复制以下提示词到输入框:")
    print()
    print("   " + "─" * 66)
    print(LIVING_ROOM_VIDEO_PROMPT)
    print("   " + "─" * 66)
    print()

    print("步骤4: 设置参数")
    print("   - 视频时长: 40秒（或最大可用时长）")
    print("   - 分辨率: 1080P")
    print("   - 帧率: 30fps")
    print("   - 风格: 真实感、照片级")
    print()

    print("步骤5: 生成并下载")
    print("   - 点击'生成'")
    print("   - 等待3-10分钟")
    print("   - 预览效果")
    print("   - 下载视频，命名为: 客厅-详细视频.mp4")
    print()

    print("=" * 70)

def main():
    """主函数"""

    print()
    print("█" * 70)
    print("█" + " " * 68 + "█")
    print("█" + "  客厅详细视频生成 - 30-40秒完整空间展示".center(66) + "█")
    print("█" + " " * 68 + "█")
    print("█" * 70)
    print()

    # 显示API配置
    print(f"🔑 API Key: {API_KEY[:20]}...")
    print(f"🌐 Base URL: {BASE_URL}")
    print()

    # 尝试API生成
    api_success = generate_video()

    if not api_success:
        print("\n⚠️  API方式暂时不可用")
        print("💡 建议: 使用Web界面生成视频")
        print()

        # 显示Web界面指南
        web_interface_guide()

    else:
        print("\n✅ 视频生成任务已提交！")
        print("📝 后续步骤:")
        print("   1. 在火山引擎控制台查看进度")
        print("   2. 等待3-10分钟生成完成")
        print("   3. 下载生成的视频")

    print()
    print("=" * 70)
    print("📁 输出建议:")
    print("   保存到: screenshots/2026-03-17-方案A-文生图效果/生成的视频/")
    print("   文件名: 客厅-详细视频.mp4")
    print("=" * 70)

if __name__ == "__main__":
    main()
