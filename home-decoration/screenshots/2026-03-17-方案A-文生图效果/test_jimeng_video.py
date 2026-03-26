"""
即梦AI视频生成测试脚本
模型：即梦AI-视频生成3.0Pro 1080P
平台：火山引擎（字节跳动）

使用方法：
1. 配置API密钥（ACCESS_KEY, SECRET_KEY, APP_ID）
2. 安装依赖：pip install requests
3. 运行：python test_jimeng_video.py
"""

import requests
import json
import time
import os

# ==================== 配置区域 ====================
# 请在这里填入你的火山引擎API密钥
# 从火山引擎控制台获取：https://console.volcengine.com/

ACCESS_KEY = "你的Access_Key_ID"  # 替换为你的Access Key ID
SECRET_KEY = "你的Secret_Access_Key"  # 替换为你的Secret Access Key
APP_ID = "你的AppID"  # 替换为你的应用ID
APP_TOKEN = "你的应用Token"  # 替换为你的应用Token（如果需要）

# API配置
API_ENDPOINT = "https://openspeech.bytedance.com/api/v1/vc/task"
CLUSTER = "volc_video_common"  # 集群ID

# 视频生成参数
VIDEO_RESOLUTION = "1080P"  # 分辨率：720P, 1080P
VIDEO_DURATION = 5  # 视频时长（秒）
VIDEO_FPS = 30  # 帧率
# ===================================================


def print_banner():
    """打印横幅"""
    print("=" * 70)
    print("即梦AI视频生成测试 - 客厅奶油风")
    print("模型：即梦AI-视频生成3.0Pro 1080P")
    print("=" * 70)
    print()


def check_config():
    """检查配置是否完整"""
    print("🔍 检查配置...")

    if ACCESS_KEY == "你的Access_Key_ID" or ACCESS_KEY == "":
        print("❌ 错误：请先配置ACCESS_KEY")
        print("   从火山引擎控制台获取：https://console.volcengine.com/")
        return False

    if APP_ID == "你的AppID" or APP_ID == "":
        print("❌ 错误：请先配置APP_ID")
        print("   在火山引擎控制台创建应用后获取")
        return False

    print("✅ 配置检查通过")
    print()
    return True


def generate_video(prompt_text):
    """
    提交视频生成任务

    Args:
        prompt_text: 视频生成的提示词

    Returns:
        任务ID或None
    """

    print("📝 提交视频生成任务...")
    print(f"📋 提示词：{prompt_text[:100]}...")
    print()

    # 构造请求头
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {ACCESS_KEY}"
    }

    # 构造请求体
    payload = {
        "app": {
            "appid": APP_ID,
            "token": APP_TOKEN,
            "cluster": CLUSTER
        },
        "user": {
            "uid": "user_001"
        },
        "video": {
            "prompt": prompt_text,
            "resolution": VIDEO_RESOLUTION,
            "duration": VIDEO_DURATION,
            "fps": VIDEO_FPS
        }
    }

    try:
        # 发送POST请求
        response = requests.post(
            API_ENDPOINT,
            headers=headers,
            json=payload,
            timeout=30
        )

        # 检查响应
        if response.status_code == 200:
            result = response.json()
            print(f"📡 响应：{json.dumps(result, indent=2, ensure_ascii=False)}")
            print()

            # 解析任务ID
            if result.get("code") == 0:
                task_id = result.get("data", {}).get("task_id")
                if task_id:
                    print(f"✅ 视频生成任务已提交！")
                    print(f"🆔 任务ID：{task_id}")
                    return task_id
                else:
                    print("❌ 响应中没有找到任务ID")
                    return None
            else:
                error_msg = result.get("message", "未知错误")
                print(f"❌ API返回错误：{error_msg}")
                return None
        else:
            print(f"❌ HTTP请求失败：{response.status_code}")
            print(f"响应内容：{response.text}")
            return None

    except Exception as e:
        print(f"❌ 发生异常：{str(e)}")
        return None


def check_task_status(task_id):
    """
    查询任务状态

    Args:
        task_id: 任务ID

    Returns:
        视频URL或None
    """

    query_url = f"{API_ENDPOINT}/{task_id}"

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {ACCESS_KEY}"
    }

    try:
        response = requests.get(
            query_url,
            headers=headers,
            timeout=30
        )

        if response.status_code == 200:
            result = response.json()

            if result.get("code") == 0:
                data = result.get("data", {})
                status = data.get("status")

                print(f"📊 任务状态：{status}")

                if status == "success":
                    video_url = data.get("video_url")
                    print(f"✅ 视频生成成功！")
                    print(f"🔗 下载地址：{video_url}")
                    return video_url
                elif status == "processing":
                    print("⏳ 视频生成中...")
                    return None
                elif status == "failed":
                    error_msg = data.get("error_msg", "未知错误")
                    print(f"❌ 视频生成失败：{error_msg}")
                    return None
                else:
                    print(f"⚠️ 未知状态：{status}")
                    return None
            else:
                error_msg = result.get("message", "未知错误")
                print(f"❌ API返回错误：{error_msg}")
                return None
        else:
            print(f"❌ HTTP请求失败：{response.status_code}")
            return None

    except Exception as e:
        print(f"❌ 发生异常：{str(e)}")
        return None


def download_video(video_url, filename):
    """
    下载视频

    Args:
        video_url: 视频URL
        filename: 保存的文件名

    Returns:
        是否成功
    """

    print()
    print(f"📥 正在下载视频...")
    print(f"💾 保存为：{filename}")

    try:
        response = requests.get(video_url, stream=True, timeout=60)

        if response.status_code == 200:
            total_size = int(response.headers.get('content-length', 0))
            downloaded_size = 0

            with open(filename, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
                        downloaded_size += len(chunk)

                        # 显示进度
                        if total_size > 0:
                            progress = (downloaded_size / total_size) * 100
                            print(f"   进度：{progress:.1f}% ({downloaded_size}/{total_size} bytes)")

            print(f"✅ 视频下载完成：{filename}")
            return True
        else:
            print(f"❌ 下载失败：HTTP {response.status_code}")
            return False

    except Exception as e:
        print(f"❌ 下载异常：{str(e)}")
        return False


def get_living_room_prompt():
    """
    获取客厅视频生成的提示词

    Returns:
        提示词字符串
    """

    prompt = """
奶油风客厅视频展示

镜头从北阳台缓慢推进，展示完整客厅空间

主要元素：
- L型沙发（米白色棉麻布艺，2800×1800mm）
- 圆形茶几（直径1000mm，奶油色岩板桌面）
- 电视柜（2400mm宽，奶油白色PET门板）
- 投影仪幕布预留位（100寸）
- 落地灯（奶油色灯罩，3000K暖光）
- 龟背竹绿植（电视柜旁）

软装：
- 窗帘（双层：纱帘+布帘，奶油白色）
- 地毯（圆形，直径2000mm，浅灰色羊毛）

灯光：
- 天花板筒灯（3-4盏，3000K暖光）
- 电视背景墙灯带（3000K暖光，柔和洗墙）
- 落地灯（3000K暖光）

整体色调：奶油白色（#FFF8E7），低饱和度，柔和过渡
风格：现代简约奶油风，照片级真实感
氛围：温馨舒适，适合家庭生活

运镜：缓慢推进，速度平稳
时长：5秒
分辨率：1080P
帧率：30fps
"""

    return prompt.strip()


def main():
    """主函数"""

    # 打印横幅
    print_banner()

    # 检查配置
    if not check_config():
        print()
        print("请先配置API密钥后再运行脚本")
        print("配置位置：脚本顶部的 ACCESS_KEY, SECRET_KEY, APP_ID")
        return

    # 获取提示词
    prompt = get_living_room_prompt()

    # 步骤1: 提交视频生成任务
    task_id = generate_video(prompt)

    if not task_id:
        print()
        print("❌ 任务提交失败，请检查：")
        print("   1. API密钥是否正确")
        print("   2. 应用是否已创建")
        print("   3. 账户是否有足够配额")
        return

    # 步骤2: 查询任务状态
    print()
    print("⏳ 查询任务状态...")
    print("-" * 70)

    max_attempts = 30  # 最多查询30次（约5分钟）
    attempt = 0
    video_url = None

    while attempt < max_attempts:
        attempt += 1
        print(f"\n【第 {attempt} 次查询】")

        # 查询状态
        video_url = check_task_status(task_id)

        if video_url:
            # 视频生成成功
            print()
            print("=" * 70)
            print("🎉 视频生成成功！")

            # 下载视频
            filename = f"客厅视频_{task_id}.mp4"
            if download_video(video_url, filename):
                print()
                print("=" * 70)
                print("✅ 测试完成！")
                print(f"📁 视频文件：{filename}")
                print(f"🆔 任务ID：{task_id}")
                print("=" * 70)

            break

        elif video_url is None:
            # 任务还在处理中，等待后继续查询
            print(f"⏰ 等待10秒后再次查询...")
            time.sleep(10)
            continue

        else:
            # 任务失败
            print()
            print("❌ 视频生成失败")
            break

    # 查询超时
    if attempt >= max_attempts and not video_url:
        print()
        print("=" * 70)
        print("⏰ 查询超时")
        print(f"🆔 任务ID：{task_id}")
        print("💡 提示：视频生成可能需要更长时间，请稍后手动查询")
        print("💡 查询地址：火山引擎控制台 - 任务管理")
        print("=" * 70)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()
        print("\n⚠️ 用户中断")
    except Exception as e:
        print()
        print(f"❌ 发生未预期的错误：{str(e)}")
        import traceback
        traceback.print_exc()
