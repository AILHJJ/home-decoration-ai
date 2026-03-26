#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
重新生成图片3：技术落地产品矩阵（优化版）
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

# 图片配置
IMAGE_MODEL = "gpt-image-1"
IMAGE_SIZE = "1024x1024"
QUALITY = "standard"

# 图片3的优化提示词
prompt = """
产品矩阵图，展示AI技术如何落地成产品

【中央核心】
AI技术能力矩阵
核心技术栈：Prompt → RAG → Agent → Workflow → MCP → Skill

【上方：3个商业化产品】

alpha智赢（指标平台）
【应用技术】Prompt工程、Agent智能体
【商业成果】5个月营收50万+、月入10-12万、92万周活、1086万访问量
【产品特点】整合通达信全指标功能、统一入口、覆盖ETF可转债全市场

通达信MCP平台
【应用技术】MCP协议开发、LangGraph框架、Prompt工程
【商业成果】近3日调用25万次、月收益预估12.5万、年化潜力150万
【技术特点】10+金融工具集成、上架阿里云华为云腾讯云火山引擎

问小达AI对话版本
【应用技术】LangGraph框架、Agent调度、Prompt工程
【用户规模】58万周活、320万访问量、7个金融垂直领域tool
【核心功能】AI写指标、AI下单、AI盯盘、A2A多智能体灵活切换

【下方：18个Agent产品】

文本生成类（9个）：
AI写指标（Prompt工程，自动生成通达信公式）
AI研报（Prompt工程，自动生成个股研究报告）
AI解盘（Prompt工程，实时解读盘中走势）
AI摘要（RAG检索增强生成，自动提取文章核心内容）
AI评论（Prompt工程，自动生成热门评论）
AI仿写（Prompt工程，资讯改写保持原创性）
AI翻译（Prompt工程，指标文案翻译）
AI智能听（Dify工作流7节点，多源资讯聚合）
债券研报解读（多模态暂未上线，解读债券研究报告）

资讯打标清洗类（8个）：
重要程度分析（Prompt工程，判断资讯重要性）
市场情绪分析（Prompt工程，分析市场情绪）
SNS质量分析（Prompt工程，评估社交媒体质量）
债券栏目细分（Prompt工程，自动归类债券内容）
涉及领域分析（Prompt工程，标注资讯所属行业）
信用观点（Prompt工程，提取债券信用评级观点）
债圈热议（Prompt工程，提取债券市场热点）
互动易评估（Prompt工程，分析上市公司回复质量）

技术处理类（1个）：
日志清洗（Prompt工程，清洗处理系统日志数据）

【底部总结】
✅ 掌握完整AI技术路径：Prompt → RAG → Agent → Workflow → MCP → Skill
✅ 技术快速转化为产品：21个产品落地
✅ 覆盖金融业务全场景：从内容生成到数据分析
✅ 商业化成功验证：50万+营收，月入22.5万+

【配色】背景白色到浅蓝色渐变、商业化产品金色橙色、Agent产品亮蓝色、技术标签绿色
【风格】产品矩阵清晰、技术到产品映射明确、数据和成果突出、专业全面
【技术要求】1024x1024分辨率、中文文字清晰无乱码、信息层次清晰
"""

print("=" * 80)
print("🎨 重新生成图片：03-技术落地产品矩阵（优化版）")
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
            img_path = os.path.join(OUTPUT_DIR, "03-技术落地产品矩阵.png")

            with open(img_path, 'wb') as f:
                for chunk in img_response.iter_content(1024):
                    f.write(chunk)

            print(f"✅ 图片已保存: {img_path}")
            print(f"📊 文件大小: {os.path.getsize(img_path) / 1024:.1f} KB")
            print("\n" + "=" * 80)
            print("✅ 图片3重新生成完成！")
            print("=" * 80)
        else:
            print(f"❌ 下载失败，状态码: {img_response.status_code}")
    else:
        print("\n❌ 错误：响应中没有图片数据")

except Exception as e:
    print(f"\n❌ 错误: {e}")
    import traceback
    traceback.print_exc()
