# 即梦AI视频生成测试指南

**测试时间:** 2026-03-17
**模型:** 即梦AI-视频生成3.0Pro 1080P
**API平台:** 火山引擎（字节跳动）

---

## 🚀 快速开始

### 方式1: 使用Python脚本（推荐）

创建测试脚本 `test_jimeng_video.py`:

```python
import requests
import json
import time

# 火山引擎API配置
# 请替换为你的实际API密钥
ACCESS_KEY = "你的Access_Key_ID"  # 从火山引擎控制台获取
SECRET_KEY = "你的Secret_Access_Key"  # 从火山引擎控制台获取
API_ENDPOINT = "https://openspeech.bytedance.com/api/v1/vc/task"  # 即梦AI API endpoint

# 视频生成参数
def generate_video(prompt_text):
    """
    使用即梦AI生成视频

    Args:
        prompt_text: 视频生成的提示词

    Returns:
        视频任务ID
    """

    # 构造请求头
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {ACCESS_KEY}"  # 或使用火山引擎的签名方式
    }

    # 构造请求体
    payload = {
        "app": {
            "appid": "your_appid",  # 你的应用ID
            "token": "your_token",  # 你的应用Token
            "cluster": "volc_video_common"  # 集群ID
        },
        "user": {
            "uid": "user_001"  # 用户ID
        },
        "video": {
            "prompt": prompt_text,  # 视频生成的提示词
            "resolution": "1080P",  # 分辨率：720P, 1080P
            "duration": 5,  # 视频时长（秒），根据模型限制
            "fps": 30,  # 帧率
            "callback_url": "https://your-callback-url.com"  # 回调URL（可选）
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
            task_id = result.get("data", {}).get("task_id")
            print(f"✅ 视频生成任务已提交！")
            print(f"任务ID: {task_id}")
            return task_id
        else:
            print(f"❌ 请求失败: {response.status_code}")
            print(f"错误信息: {response.text}")
            return None

    except Exception as e:
        print(f"❌ 发生错误: {str(e)}")
        return None

# 查询任务状态
def check_task_status(task_id):
    """
    查询视频生成任务状态

    Args:
        task_id: 任务ID

    Returns:
        任务状态和结果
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
            status = result.get("data", {}).get("status")
            print(f"任务状态: {status}")

            if status == "success":
                video_url = result.get("data", {}).get("video_url")
                print(f"✅ 视频生成成功！")
                print(f"下载地址: {video_url}")
                return video_url
            elif status == "processing":
                print("⏳ 视频生成中，请稍后查询...")
                return None
            elif status == "failed":
                error_msg = result.get("data", {}).get("error_msg")
                print(f"❌ 视频生成失败: {error_msg}")
                return None
        else:
            print(f"❌ 查询失败: {response.status_code}")
            return None

    except Exception as e:
        print(f"❌ 发生错误: {str(e)}")
        return None

# 主测试函数
def main():
    """主测试函数"""

    print("="*60)
    print("即梦AI视频生成测试")
    print("="*60)

    # 客厅视频提示词（简化版，适合视频生成）
    prompt = """
    奶油风客厅视频展示，从北阳台看向客厅的视角

    镜头缓慢推进，展示完整客厅空间
    L型沙发（米白色棉麻布艺，2800×1800mm）
    圆形茶几（直径1000mm，奶油色）
    电视柜（奶油白色，2400mm宽）
    投影仪幕布预留位（100寸）

    灯光：3000K暖白光，温馨舒适
    整体色调：奶油白色（#FFF8E7），低饱和度
    风格：现代简约奶油风，照片级真实感
    时长：5-10秒
    分辨率：1080P
    """

    # 步骤1: 提交视频生成任务
    print("\n📝 步骤1: 提交视频生成任务...")
    task_id = generate_video(prompt)

    if not task_id:
        print("❌ 任务提交失败，请检查API密钥和参数")
        return

    # 步骤2: 等待并查询任务状态
    print("\n⏳ 步骤2: 查询任务状态...")
    max_attempts = 20  # 最多查询20次
    attempt = 0

    while attempt < max_attempts:
        attempt += 1
        print(f"\n第 {attempt} 次查询...")

        video_url = check_task_status(task_id)

        if video_url:
            print(f"\n🎉 测试成功！视频已生成")
            print(f"下载地址: {video_url}")

            # 下载视频
            print(f"\n📥 正在下载视频...")
            video_response = requests.get(video_url, stream=True)

            if video_response.status_code == 200:
                filename = f"客厅视频_{task_id}.mp4"
                with open(filename, 'wb') as f:
                    for chunk in video_response.iter_content(chunk_size=8192):
                        f.write(chunk)
                print(f"✅ 视频已保存到: {filename}")
            else:
                print(f"❌ 下载失败: {video_response.status_code}")

            break
        elif video_url is None:
            # 任务还在处理中，等待后继续查询
            time.sleep(10)  # 等待10秒后再次查询
            continue
        else:
            print("❌ 视频生成失败")
            break

    if attempt >= max_attempts:
        print("\n⏰ 查询超时，请稍后手动查询")
        print(f"任务ID: {task_id}")

if __name__ == "__main__":
    main()
```

---

### 方式2: 使用cURL命令（快速测试）

```bash
# 替换以下变量
YOUR_ACCESS_KEY="your_access_key_here"
YOUR_APP_ID="your_app_id_here"

# 提交视频生成任务
curl -X POST "https://openspeech.bytedance.com/api/v1/vc/task" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $YOUR_ACCESS_KEY" \
  -d '{
    "app": {
      "appid": "'$YOUR_APP_ID'",
      "token": "your_token",
      "cluster": "volc_video_common"
    },
    "user": {
      "uid": "user_001"
    },
    "video": {
      "prompt": "奶油风客厅，L型沙发，米白色，温馨舒适，照片级真实感",
      "resolution": "1080P",
      "duration": 5,
      "fps": 30
    }
  }'
```

---

## 🔑 获取API密钥

### 步骤1: 登录火山引擎控制台

1. 访问: https://console.volcengine.com/
2. 使用你的字节跳动账号登录

### 步骤2: 创建应用

1. 进入"即梦AI"或"视频生成"服务
2. 点击"创建应用"
3. 记录以下信息：
   - **AppID**: 应用ID
   - **Access Key**: 访问密钥ID
   - **Secret Key**: 秘密访问密钥

### 步骤3: 配置API密钥

将获取的密钥配置到测试脚本中：

```python
ACCESS_KEY = "你的Access_Key_ID"
SECRET_KEY = "你的Secret_Access_Key"
APP_ID = "你的AppID"
```

---

## 📊 视频生成提示词模板

### 简化版提示词（5秒视频）

```
奶油风客厅，从北阳台看向客厅
L型沙发，米白色棉麻布艺
圆形茶几，奶油色
电视柜，奶油白色
灯光：3000K暖白光
色调：奶油白色，低饱和度
风格：现代简约，照片级真实感
时长：5秒，分辨率：1080P
```

### 详细版提示词（10秒视频）

```
奶油风客厅视频展示
镜头从北阳台缓慢推进

L型沙发（2800×1800mm，米白色棉麻布艺）
圆形茶几（直径1000mm，奶油色岩板桌面）
电视柜（2400mm宽，奶油白色PET门板）
投影仪幕布预留位（100寸）
落地灯（奶油色灯罩，3000K暖光）
龟背竹绿植（电视柜旁）

窗帘：双层（纱帘+布帘），奶油白色
地毯：圆形（直径2000mm），浅灰色羊毛

灯光：
- 天花板筒灯（3-4盏，3000K暖光）
- 电视背景墙灯带（3000K暖光，柔和洗墙）
- 落地灯（3000K暖光）

整体色调：奶油白色（#FFF8E7），低饱和度
风格：现代简约奶油风，照片级真实感
时长：10秒，分辨率：1080P，帧率：30fps
```

---

## ⚙️ API参数说明

### 视频参数

| 参数 | 类型 | 说明 | 可选值 |
|------|------|------|--------|
| prompt | String | 视频生成的提示词 | 必填 |
| resolution | String | 视频分辨率 | "720P", "1080P" |
| duration | Integer | 视频时长（秒） | 根据模型限制，通常5-10秒 |
| fps | Integer | 帧率 | 24, 30, 60 |
| callback_url | String | 回调URL | 可选 |

### 响应参数

| 参数 | 类型 | 说明 |
|------|------|------|
| task_id | String | 任务ID |
| status | String | 任务状态：processing, success, failed |
| video_url | String | 视频下载地址（成功时） |
| error_msg | String | 错误信息（失败时） |

---

## 🎯 测试流程

### 第1步: 确认API密钥
- [ ] 登录火山引擎控制台
- [ ] 获取Access Key和Secret Key
- [ ] 获取AppID

### 第2步: 配置测试脚本
- [ ] 修改Python脚本中的API密钥
- [ ] 安装依赖：`pip install requests`

### 第3步: 运行测试
```bash
python test_jimeng_video.py
```

### 第4步: 查看结果
- 脚本会自动查询任务状态
- 视频生成成功后自动下载
- 保存为 `客厅视频_{task_id}.mp4`

---

## 💡 使用建议

### 提示词优化

1. **简洁明确**: 视频生成模型的提示词不宜过长
2. **重点突出**: 强调关键元素（色调、风格、主体）
3. **时长控制**: 先生成5秒短视频测试，成功后再生成10秒

### 参数调整

1. **分辨率**: 1080P效果更好，但生成时间更长
2. **帧率**: 30fps是标准帧率，流畅度好
3. **时长**: 建议从5秒开始测试

### 任务查询

1. 视频生成通常需要1-5分钟
2. 建议每隔10秒查询一次
3. 最多查询20次（约3分钟）

---

## 🔧 常见问题

### Q1: 提示"Access Denied"
**解决:** 检查API密钥是否正确，确认密钥有视频生成权限

### Q2: 提示"App Not Found"
**解决:** 检查AppID是否正确，确认应用已创建

### Q3: 视频生成失败
**解决:**
- 检查提示词是否过长
- 尝试简化提示词
- 检查参数是否符合模型限制

### Q4: 查询超时
**解决:**
- 视频生成可能需要较长时间
- 增加查询次数或延长等待时间
- 使用callback_url接收完成通知

---

## 📞 技术支持

**火山引擎文档:**
- API文档: https://www.volcengine.com/docs/xxxx
- 即梦AI文档: https://www.volcengine.com/docs/xxxx

**字节跳动AI实验室:**
- 即梦AI官网: https://jimeng.jianying.com/
- 技术支持: support@volcengine.com

---

**测试脚本版本:** v1.0
**创建时间:** 2026-03-17
**适用模型:** 即梦AI-视频生成3.0Pro 1080P
