#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成MCP vs Skills对比说明图
澄清"MCP被Skills淘汰"的误区，展示两者的互补关系
"""

import openai
import requests
import sys
import os
import time

# 修复Windows控制台编码问题
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# API配置
API_KEY = "sk-VSGOymC35G1R2MossTYJX744VjNwKEsIxg65K77vbtZM6l46"
BASE_URL = "https://api.lingyaai.cn/v1"

# 配置OpenAI客户端
client = openai.OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL
)

# 输出目录
OUTPUT_DIR = "D:\\your-mcp-proxy\\AITY_VIP\\home-decoration\\job\\配图-老板版-最终版"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 图片配置
IMAGE_MODEL = "gpt-image-1"
IMAGE_SIZE = "1024x1024"
QUALITY = "standard"

# MCP vs Skills对比图提示词
prompt = """
MCP vs Skills对比说明图，展示两者的互补关系和协同效应

【顶部大标题】
MCP vs Skills 互补关系图
副标题：澄清"MCP被Skills淘汰"的误区

【中央核心概念】
⚠️ 常见误解：Skills会取代MCP
✅ 正确理解：MCP和Skills是互补关系，不是竞争关系！

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

【左侧：MCP（工具层）】

MCP = Model Context Protocol
定位：工具协议标准（Protocol）
角色：AI的"工具箱标准"
价值：提供统一的工具接口

核心特点：
• 跨平台兼容性（Claude、ChatGPT、豆包等）
• 工具复用（一个MCP Server可被多个Skills使用）
• 开放协议（类似HTTP、WebSocket等标准）
• 技术标准化

我的项目：通达信MCP平台
• 10+金融工具集成
• 近3日调用25万次
• 月收益预估12.5万
• 上架阿里云、华为云、腾讯云、火山引擎

颜色：蓝色（#2196F3）

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

【右侧：Skills（能力层）】

Skills = OpenAI Skills
定位：能力封装格式（Format）
角色：AI的"专业技能包"
价值：提供特定领域的专业能力

核心特点：
• 领域专业化（产品经理、编程、运营等）
• 用户友好（低代码开发）
• 知识封装（System Prompt + 知识库）
• 快速集成

我的探索：Skills应用
• 产品经理Skills（需求分析、产品设计）
• 编程Skills（代码生成、调试）
• 运营Skills（内容生成、数据分析）

颜色：绿色（#4CAF50）

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

【中央：MCP如何变成Skills？】

MCP Server → 封装（Wrapper） → Skill

示例：
通达信MCP Server
• 提供10个金融工具
• 股票查询、财务数据、技术分析等
         ↓ 封装
金融分析Skill
• System Prompt："你是专业的金融分析师..."
• 知识库：金融分析最佳实践
• 工具：调用MCP Server的10个工具

关键点：
✅ MCP提供工具能力（底层）
✅ Skill提供使用工具的智慧（上层）
✅ MCP可以被Skill调用（不是替代，而是封装）

类比：
• MCP = 插座标准（USB接口）
• Skills = 电器（使用插座的设备）
• 插座标准不会被电器淘汰！

颜色：紫色（#9C27B0）

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

【下方：MCP + Skills 协同效应】

最佳实践公式：
MCP Server（工具） + Skill（智慧） = 完整AI解决方案

实际案例：问小达AI对话版本
• MCP部分：提供7个金融垂直领域工具
• Skills部分：产品经理Skill、金融分析师Skill
• LangGraph调度：智能调用Skills和MCP Tools
• 成果：58万周活、320万访问量

协同优势：
• MCP提供标准化工具（跨平台、可复用）
• Skills提供专业能力（领域知识、最佳实践）
• 两者结合 = 强大的AI解决方案

颜色：金色/橙色（#FF9800）

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

【底部：我的核心优势】

掌握完整AI技术路径：
Prompt → RAG → Agent → Workflow → MCP → Skill
                                         ↓
                                    商业化落地

实战能力：
✅ MCP开发（通达信MCP商业化成功，月收益12.5万）
✅ Skills设计（产品经理、编程、运营Skills）
✅ MCP + Skills 结合（问小达3.0实践）
✅ AI产品经理视角（技术 + 商业）

核心价值：
不仅能用AI工具，还能设计和开发AI工具，并将AI技术转化为商业价值（50万+营收，21个产品）

颜色：深蓝色（#1565C0）

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

【配色方案】
- 背景：白色到浅紫色渐变（#FFFFFF到#F3E5F5）
- MCP：蓝色（#2196F3）
- Skills：绿色（#4CAF50）
- MCP→Skills封装：紫色（#9C27B0）
- MCP + Skills协同：金色/橙色（#FF9800）
- 核心优势：深蓝色（#1565C0）
- 标题：深蓝色（#1565C0）
- 文字：深灰色（#212121）

【风格】
• 对比清晰
• 关系明确
• 逻辑性强
• 专业有说服力

【技术要求】
• 1024x1024分辨率
• 照片级渲染质量
• 中文文字清晰无乱码（使用UTF-8编码）
• 信息层次清晰
"""

print("=" * 80)
print("🎨 生成MCP vs Skills对比说明图")
print("=" * 80)

try:
    print("\n[1/3] 正在调用图片生成API...")
    print(f"模型: {IMAGE_MODEL}")
    print(f"尺寸: {IMAGE_SIZE}")

    start_time = time.time()

    # 调用图片生成API
    response = client.images.generate(
        model=IMAGE_MODEL,
        prompt=prompt,
        size=IMAGE_SIZE,
        quality=QUALITY,
        n=1,
    )

    end_time = time.time()
    elapsed_time = end_time - start_time

    print(f"\n[2/3] API调用成功！耗时: {elapsed_time:.2f}秒")

    # 获取图片URL
    if hasattr(response, 'data') and len(response.data) > 0:
        image_url = response.data[0].url

        print(f"\n[3/3] 图片生成成功！")
        print(f"\n图片URL: {image_url}")

        # 下载图片
        print(f"\n正在下载图片...")
        img_response = requests.get(image_url, stream=True, timeout=120)

        if img_response.status_code == 200:
            img_path = os.path.join(OUTPUT_DIR, "06-MCP-vs-Skills对比说明.png")

            with open(img_path, 'wb') as f:
                for chunk in img_response.iter_content(1024):
                    f.write(chunk)

            print(f"✅ 图片已保存: {img_path}")
            print(f"📊 文件大小: {os.path.getsize(img_path) / 1024:.1f} KB")
            print("\n" + "=" * 80)
            print("✅ MCP vs Skills对比说明图生成完成！")
            print("=" * 80)
            print("\n📝 这张图说明：")
            print("1. MCP和Skills是互补关系，不是竞争关系")
            print("2. MCP提供工具（工具层），Skills提供智慧（能力层）")
            print("3. MCP可以被封装成Skill（不是替代）")
            print("4. MCP + Skills = 完整的AI解决方案")
            print("5. 我同时掌握MCP和Skills，具备完整的技术能力")
        else:
            print(f"❌ 下载失败，状态码: {img_response.status_code}")
    else:
        print("\n❌ 错误：响应中没有图片数据")

except Exception as e:
    print(f"\n❌ 错误: {e}")
    import traceback
    traceback.print_exc()
