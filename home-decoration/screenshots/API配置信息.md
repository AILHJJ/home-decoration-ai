# 图像生成API配置信息

**📋 更新时间：** 2026-03-18 11:30

---

## API基本信息

| 项目 | 值 |
|------|-----|
| **API提供商** | 灵芽AI (LingYa AI) |
| **BASE_URL** | `https://api.lingyaai.cn` |
| **Endpoint** | `/v1/chat/completions` |
| **认证方式** | Bearer Token |

---

## API密钥

```
sk-VSGOymC35G1R2MossTYJX744VjNwKEsIxg65K77vbtZM6l46
```

**⚠️ 注意：** 请妥善保管API密钥，不要泄露给他人

---

## 使用的模型

| 模型名称 | 说明 |
|---------|------|
| **gpt-image-1** | 主要图像生成模型（推荐） |
| gpt-image-1.5 | 备选模型 |
| qwen-image-max | 备选模型 |
| z-image-turbo | 快速生成模型 |

---

## API调用示例

### Python代码

```python
import requests
import json
import time

# API配置
API_KEY = "sk-VSGOymC35G1R2MossTYJX744VjNwKEsIxg65K77vbtZM6l46"
BASE_URL = "https://api.lingyaai.cn"
endpoint = f"{BASE_URL}/v1/chat/completions"

# 请求头
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# 请求数据
data = {
    "model": "gpt-image-1",
    "messages": [
        {
            "role": "user",
            "content": "你的提示词在这里"
        }
    ],
    "max_tokens": 1000
}

# 发送请求
response = requests.post(endpoint, headers=headers, json=data, timeout=180)

# 处理响应
if response.status_code == 200:
    result = response.json()
    content = result['choices'][0]['message']['content']

    # 提取图片URL（格式: ![image](URL)）
    if '![image](' in content:
        start = content.find('![image](') + len('![image](')
        end = content.find(')', start)
        image_url = content[start:end]
        print(f"图片URL: {image_url}")
```

---

## API特性

| 特性 | 说明 |
|------|------|
| **响应时间** | 通常50-100秒 |
| **超时设置** | 建议设置180秒 |
| **图片格式** | PNG |
| **图片尺寸** | 1024x1024 或更大 |
| **提示词长度** | 支持长提示词（1000+字符） |
| **并发限制** | 建议间隔5秒以上 |

---

## 响应格式

```json
{
  "choices": [
    {
      "message": {
        "content": "![image](https://oss.filenest.top/uploads/xxx.png)"
      }
    }
  ]
}
```

---

## 图片存储

- **图片托管**：oss.filenest.top
- **本地保存**：自动保存到 `screenshots\3D效果图\` 目录
- **信息记录**：同时生成 `xxx_信息.txt` 记录详细信息

---

## 输出目录

```
D:\your-mcp-proxy\AITY_VIP\home-decoration\screenshots\3D效果图\
```

---

## 常见错误处理

| 错误代码 | 说明 | 解决方法 |
|---------|------|---------|
| 401 | 认证失败 | 检查API密钥是否正确 |
| 400 | 请求错误 | 检查提示词格式 |
| 404 | Endpoint不存在 | 检查BASE_URL和路径 |
| 500 | 服务器错误 | 稍后重试 |
| timeout | 请求超时 | 增加timeout参数或稍后重试 |

---

## 最佳实践

1. **提示词优化**
   - 详细描述空间关系
   - 明确标注方向和位置
   - 包含材质、颜色、光照信息

2. **批量生成**
   - 每次请求间隔5秒
   - 保存详细日志
   - 及时下载图片

3. **错误处理**
   - 设置合理超时时间
   - 保存错误信息
   - 支持断点续传

---

**版本：** v1.0
**最后更新：** 2026-03-18 11:30
