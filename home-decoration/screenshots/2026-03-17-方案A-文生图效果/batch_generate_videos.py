# 即梦AI视频生成 - 完整批量生成方案

**创建时间:** 2026-03-17
**用途:** 批量生成客厅及其他空间的效果图视频
**模型:** 即梦AI-视频生成3.0Pro 1080P

---

## 📋 方案A: API批量生成（如果API可用）

### 前提条件

1. ✅ API密钥已获取（从数据库）：`d2d9a61f-6c5a-4f48-a7e7-364c430b0219`
2. ⚠️ 需要确认视频生成API的endpoint是否可用
3. ⚠️ 需要确认API是否支持视频生成（可能需要单独开通）

### 步骤1: 测试API

```bash
# 安装依赖
pip install requests

# 运行测试脚本
cd "D:\your-mcp-proxy\AITY_VIP\home-decoration\screenshots\2026-03-17-方案A-文生图效果"
python test_volcengine_api.py
```

**预期结果:**
- ✅ 如果API可用 → 进行批量生成
- ❌ 如果API不可用 → 使用方案B（Web界面）

---

### 步骤2: 批量生成视频

如果API测试通过，使用以下脚本批量生成：<tool_call>Write<arg_key>content</arg_key><arg_value>"""
批量生成视频脚本 - 客厅奶油风
使用即梦AI API批量生成多个空间的视频
"""

import requests
import json
import time
import os
import sys
import io

# 设置标准输出为UTF-8编码
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# API配置
API_KEY = "d2d9a61f-6c5a-4f48-a7e7-364c430b0219"
BASE_URL = "https://ark.cn-beijing.volces.com/api/v3"
VIDEO_ENDPOINT = f"{BASE_URL}/videos/generations"  # 根据测试结果调整

# 输出目录
OUTPUT_DIR = "screenshots/2026-03-17-方案A-文生图效果/生成的视频"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 视频生成配置
VIDEO_CONFIG = {
    "resolution": "1080P",
    "duration": 10,  # 时长（秒）
    "fps": 30
}

# 各空间的视频提示词
SPACE_PROMPTS = {
    "客厅": {
        "prompt": """
奶油风客厅视频展示

镜头从北阳台缓慢推进，展示完整客厅空间

主要元素：
- L型沙发（2800×1800mm，米白色棉麻布艺）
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

运镜：缓慢推进，速度平稳
整体色调：奶油白色（#FFF8E7），低饱和度
风格：现代简约奶油风，照片级真实感
        """.strip(),
        "description": "客厅全景，从北阳台看向客厅",
        "filename": "01-客厅-全景.mp4"
    },

    "客厅-沙发特写": {
        "prompt": """
奶油风客厅沙发区域特写

镜头环绕L型沙发拍摄

元素：
- L型沙发细节（棉麻布艺纹理、奶油色、缝线）
- 抱枕（随意摆放，生活化）
- 茶几（岩板桌面、遥控器、水杯、杂志）
- 地毯（浅灰色羊毛、质感）
- 落地灯（暖光照明）

运镜：环绕拍摄，展示沙发细节
色调：奶油白色，温馨舒适
        """.strip(),
        "description": "沙发区域特写",
        "filename": "02-客厅-沙发特写.mp4"
    },

    "客厅-电视墙特写": {
        "prompt": """
奶油风电视背景墙特写

镜头推进至电视柜

元素：
- 电视柜（奶油白色PET门板、极简拉手）
- 投影仪幕布预留位（100寸）
- 电视背景墙灯带（3000K暖光，柔和洗墙）
- 绿植（龟背竹，生机勃勃）
- 电视柜上花瓶（干花装饰）

运镜：推进至电视柜，聚焦灯带效果
色调：奶油白色，灯光温馨
        """.strip(),
        "description": "电视背景墙特写",
        "filename": "03-客厅-电视墙特写.mp4"
    },

    "餐厅": {
        "prompt": """
奶油风餐厅视频

从客厅看向餐厅

元素：
- 岛台（1300×700mm，奶油白色，多功能备菜区）
- 餐桌（1500×900mm，浅木色，6人座）
- 餐椅（6把，奶油色布艺）
- 餐边柜（2400mm到顶，玻璃门展示区）
- 岛台吊灯（3000K暖光）

运镜：从客厅平移至餐厅
色调：奶油白色，温馨用餐氛围
        """.strip(),
        "description": "餐厅全景",
        "filename": "04-餐厅.mp4"
    },

    "主卧": {
        "prompt": """
奶油风主卧视频

元素：
- 双人床（1800×2000mm，奶油色）
- 衣帽间入口（窗帘遮挡）
- 床头灯（两侧各1盏，3000K暖光）
- 椅子（浅橡木色）

运镜：从门口看向床
色调：奶油白色，舒适睡眠环境
        """.strip(),
        "description": "主卧全景",
        "filename": "05-主卧.mp4"
    },

    "衣帽间": {
        "prompt": """
奶油风衣帽间U型布局

元素：
- U型布局（三面柜体到顶）
- 左侧挂衣区（长衣+短衣）
- 右侧挂衣+叠放区
- 中间梳妆台（镜柜、抽屉）
- 窗帘遮挡

运镜：环绕拍摄U型空间
色调：奶油白色，收纳功能齐全
        """.strip(),
        "description": "主卧衣帽间内部",
        "filename": "06-衣帽间.mp4"
    },

    "厨房": {
        "prompt": """
奶油风厨房U型橱柜

元素：
- U型橱柜布局
- 到顶吊柜（最大化收纳）
- 地柜（洗碗机、抽屉、拉篮）
- 台面留孔（丢垃圾设计）
- 水槽（大单槽+抽拉龙头）

运镜：展示U型布局
色调：奶油白色，功能齐全
        """.strip(),
        "description": "厨房全景",
        "filename": "07-厨房.mp4"
    },

    "玄关": {
        "prompt": """
奶油风玄关

元素：
- 到顶鞋柜（1200×350×2400mm）
- 底部留空（放常穿鞋）
- 中空置物台（钥匙、快递）
- 全身镜
- 挂衣钩

运镜：从门口看向鞋柜
色调：奶油白色，实用美观
        """.strip(),
        "description": "玄关鞋柜",
        "filename": "08-玄关.mp4"
    }
}

def generate_video(space_name, config):
    """生成单个空间的视频"""

    print(f"\n{'='*70}")
    print(f"🎬 生成视频: {space_name}")
    print(f"📝 描述: {config['description']}")
    print(f"{'='*70}")

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "jimeng-video-3.0-pro",  # 根据实际情况调整
        "prompt": config["prompt"],
        **VIDEO_CONFIG
    }

    try:
        print("📡 提交任务...")
        response = requests.post(
            VIDEO_ENDPOINT,
            headers=headers,
            json=payload,
            timeout=60
        )

        print(f"📊 状态码: {response.status_code}")

        if response.status_code == 200:
            result = response.json()

            # 检查响应格式
            if "id" in result:
                task_id = result["id"]
            elif "task_id" in result:
                task_id = result["task_id"]
            elif "data" in result and "task_id" in result["data"]:
                task_id = result["data"]["task_id"]
            else:
                task_id = None

            if task_id:
                print(f"✅ 任务已提交！")
                print(f"🆔 任务ID: {task_id}")

                # 等待并查询结果
                video_url = wait_for_completion(task_id)

                if video_url:
                    # 下载视频
                    download_video(video_url, config["filename"])
                    return True
            else:
                # 可能直接返回视频
                print("⚠️  响应格式特殊，可能直接返回视频")
                print(f"📋 响应: {json.dumps(result, indent=2, ensure_ascii=False)[:500]}")

        else:
            print(f"❌ 生成失败: {response.text[:200]}")
            return False

    except Exception as e:
        print(f"❌ 错误: {str(e)}")
        return False

def wait_for_completion(task_id, max_wait=300):
    """等待任务完成"""

    print(f"\n⏳ 等待视频生成...")

    start_time = time.time()
    check_interval = 10  # 每10秒查询一次

    while time.time() - start_time < max_wait:
        time.sleep(check_interval)

        try:
            # 查询任务状态
            response = requests.get(
                f"{VIDEO_ENDPOINT}/{task_id}",
                headers={"Authorization": f"Bearer {API_KEY}"},
                timeout=30
            )

            if response.status_code == 200:
                result = response.json()

                # 检查状态
                status = result.get("status", "")

                if status == "success" or status == "completed":
                    video_url = result.get("video_url") or result.get("data", {}).get("video_url")
                    print(f"✅ 视频生成成功！")
                    print(f"🔗 视频URL: {video_url}")
                    return video_url

                elif status == "processing" or status == "pending":
                    elapsed = int(time.time() - start_time)
                    print(f"⏳ 生成中... ({elapsed}s)")
                    continue

                elif status == "failed":
                    error = result.get("error", "未知错误")
                    print(f"❌ 生成失败: {error}")
                    return None

                else:
                    print(f"⚠️  未知状态: {status}")
                    continue
            else:
                print(f"⚠️  查询失败: {response.status_code}")
                continue

        except Exception as e:
            print(f"⚠️  查询错误: {str(e)}")
            continue

    print(f"\n⏰ 等待超时（{max_wait}秒）")
    return None

def download_video(video_url, filename):
    """下载视频"""

    output_path = os.path.join(OUTPUT_DIR, filename)

    print(f"\n📥 下载视频...")
    print(f"💾 保存为: {output_path}")

    try:
        response = requests.get(video_url, stream=True, timeout=120)

        if response.status_code == 200:
            total_size = int(response.headers.get('content-length', 0))
            downloaded = 0

            with open(output_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
                        downloaded += len(chunk)

                        if total_size > 0:
                            progress = (downloaded / total_size) * 100
                            print(f"   进度: {progress:.1f}%")

            print(f"✅ 视频已保存: {output_path}")
            return True
        else:
            print(f"❌ 下载失败: HTTP {response.status_code}")
            return False

    except Exception as e:
        print(f"❌ 下载错误: {str(e)}")
        return False

def batch_generate():
    """批量生成所有视频"""

    print("\n")
    print("█" * 70)
    print("█" + " " * 68 + "█")
    print("█" + "  批量生成视频 - 客厅奶油风".center(66) + "█")
    print("█" + " " * 68 + "█")
    print("█" * 70)
    print()

    print(f"📋 总计: {len(SPACE_PROMPTS)} 个空间")
    print(f"📁 输出目录: {OUTPUT_DIR}")
    print()

    # 统计
    success_count = 0
    failed_count = 0

    # 依次生成
    for i, (space_name, config) in enumerate(SPACE_PROMPTS.items(), 1):
        print(f"\n[{i}/{len(SPACE_PROMPTS)}] 处理: {space_name}")

        if generate_video(space_name, config):
            success_count += 1
        else:
            failed_count += 1

        # 间隔，避免请求过快
        if i < len(SPACE_PROMPTS):
            print("\n⏱️  等待5秒后处理下一个...")
            time.sleep(5)

    # 总结
    print("\n" + "=" * 70)
    print("📊 生成总结")
    print("=" * 70)
    print(f"✅ 成功: {success_count} 个")
    print(f"❌ 失败: {failed_count} 个")
    print(f"📁 输出目录: {OUTPUT_DIR}")
    print("=" * 70)

if __name__ == "__main__":
    try:
        batch_generate()
    except KeyboardInterrupt:
        print("\n\n⚠️ 用户中断")
    except Exception as e:
        print(f"\n\n❌ 错误: {str(e)}")
        import traceback
        traceback.print_exc()
