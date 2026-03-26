#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成AI产品经理工作成果汇报图片（老板版-最终版）
结合商业价值展示 + AI技术能力展示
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

# 5张图片的提示词（简化版，确保图片生成质量）
IMAGE_PROMPTS = [
    {
        "name": "01-核心成果总览",
        "filename": "01-核心成果总览.png",
        "prompt": """
商业成果汇报图，展示2025年度AI应用工作核心成果

【顶部标题】
大标题：2025年度AI应用工作成果汇报
副标题：AI技术驱动 + 商业化成功

【中央核心数据 - 超大字号金色】
💰 5个月营收：50万+
💰 月收入：22.5万+
👥 周活用户：150万+
📊 总访问量：1406万+

【左下角：产品成果】
🎯 21个AI产品落地（3个商业化产品 + 18个Agent应用）
⚡ 开发效率：提升3-5倍
💰 成本降低：60%+

【右下角：技术能力】
🧠 掌握完整AI技术路径：Prompt → RAG → Agent → Workflow → MCP → Skill
📊 主导技术选型与落地
🚀 建立AI技术壁垒

【配色】
- 背景：白色到浅金色渐变
- 核心数据：金色/橙色（#FFD700、#FF9800），超大字号
- 用户数据：亮蓝色（#2196F3）
- 标题：深蓝色（#1565C0）

【风格】商务专业、数据醒目、冲击力强
【技术要求】1024x1024分辨率、照片级渲染质量、中文文字清晰无乱码
        """
    },

    {
        "name": "02-AI技术能力演进路线",
        "filename": "02-AI技术能力演进路线.png",
        "prompt": """
AI技术路线图，展示AI应用全周期技术路径与实际应用

【顶部大标题】
AI应用全周期技术路径
副标题：掌握完整的AI技术演进路线

【6个阶段流程图，从左到右用箭头连接】

1️⃣ Prompt（提示词工程）
• System Prompt设计、Few-shot Prompting、Chain-of-Thought推理、ReAct框架
• 应用：问小达AI助手设计、金融查询优化
• 成果：21个产品的Prompt设计

2️⃣ RAG（检索增强生成）
• 向量检索、文档向量化、知识库问答
• 应用：AI摘要Agent
• 成果：AI摘要功能（2天开发）

3️⃣ Agent（智能体）
• 智能体调度、A2A协作、LangGraph框架
• 应用：18个Agent产品、问小达3.0多智能体调度
• 成果：文本生成9个、资讯打标8个、技术处理1个

4️⃣ Workflow（工作流）
• Dify工作流编排、复杂业务流程设计
• 应用：AI智能听（7节点工作流）
• 成果：AI智能听功能（3-5天开发）

5️⃣ MCP（模型上下文协议）
• MCP协议开发、工具集成、云平台上架
• 应用：通达信MCP平台、10+金融工具
• 成果：近3日调用25万次、月收益预估12.5万

6️⃣ Skill（技能应用）
• OpenAI Skills应用、Skills与Agent集成
• 应用：产品经理Skills、编程Skills、运营Skills
• 成果：前沿技术跟踪、公司重点研究方向

【底部总结】
完整技术路径：Prompt → RAG → Agent → Workflow → MCP → Skill
实战成果：21个AI产品落地（3个核心商业项目 + 18个Agent）

【配色】6个阶段渐变色（蓝→青→绿→橙→紫→粉）
【风格】技术路线清晰、信息全面、专业有说服力
【技术要求】1024x1024分辨率、中文文字清晰无乱码、信息层次清晰
        """
    },

    {
        "name": "03-技术落地产品矩阵",
        "filename": "03-技术落地产品矩阵.png",
        "prompt": """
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
    },

    {
        "name": "04-alpha智赢商业化成功案例",
        "filename": "04-alpha智赢商业化成功案例.png",
        "prompt": """
商业化成功案例图，展示alpha智赢产品的收入增长历程

【顶部标题】
alpha智赢（指标平台）商业化成功案例
副标题：从免费到付费的商业模式突破

【中央核心 - 收入增长曲线图】
⬆️ 收入曲线从0上升到50万+
关键节点标注：
• 10月：产品上线（0收入）
• 11月：推出算力包 ⭐
• 11-12月：营收30万 📈
• 1-3月：月入10-12万（稳定）💰

【左上角：用户规模】
👥 周活：92万
📊 访问量：1086万

【右上角：商业模式】
模式：Freemium（免费+付费）
定价：算力包增值服务
转化：从免费到付费成功转型

【左下角：产品设计】
✅ 整合通达信全指标功能
✅ 统一入口，降低使用门槛
✅ 覆盖ETF、可转债全市场

【右下角：我的贡献】
🎯 产品设计：整合功能，统一入口
🎯 商业模式：设计算力包付费模式
🎯 数据驱动：持续优化，提升转化率
🎯 团队协作：推动产品从0到1落地

【配色】
- 背景：白色到浅蓝色渐变
- 收入曲线：金色/橙色（#FF9800），粗线条
- 关键节点：红色圆点突出
- 数据：金色/橙色（#FFD700）

【风格】数据可视化清晰、曲线图醒目、商务专业、成果导向
【技术要求】1024x1024分辨率、中文文字清晰无乱码、收入曲线图清晰醒目
        """
    },

    {
        "name": "05-AI模式vs传统模式对比",
        "filename": "05-AI模式vs传统模式对比.png",
        "prompt": """
效率对比图，展示AI模式相比传统模式的优势

【顶部标题】
AI开发模式 vs 传统开发模式
副标题：效率提升、成本降低、快速验证

【左栏：传统开发模式】（灰色调）
开发周期：1-2周/个
团队规模：3-5人
试错成本：高
产品数量：5-7个/年
图标：🐌
颜色：灰色（#9E9E9E）

【右栏：AI开发模式】（金色/绿色调，突出）✨
开发周期：1-2天/个 ⚡
团队规模：1-2人
试错成本：降低60%+
产品数量：21个/年
图标：🚀
颜色：金色/绿色（#4CAF50）

【中央核心对比数据 - 超大字号】
效率提升：3-5倍 ⬆️
成本降低：60%+ 💰
产品数量：3倍 🎯

【底部：核心价值】
💡 快速验证需求，降低试错成本
💡 用AI技术提升团队效率
💡 建立技术壁垒，提升竞争力
💡 抢占市场先机

【配色】
- 背景：白色
- 左栏：灰色调（#E0E0E0）
- 右栏：金色/绿色调（#E8F5E9）
- 中央数据：金色/橙色（#FF9800），超大字号

【风格】对比清晰、数据突出、视觉冲击力强、优势明显
【技术要求】1024x1024分辨率、中文文字清晰无乱码、左右对比明显
        """
    }
]

def generate_image(prompt_info):
    """生成单张图片"""

    print(f"\n{'='*80}")
    print(f"🎨 生成图片: {prompt_info['name']}")
    print(f"📝 文件名: {prompt_info['filename']}")
    print(f"{'='*80}")

    try:
        print("\n[1/3] 正在调用图片生成API...")
        print(f"模型: {IMAGE_MODEL}")
        print(f"尺寸: {IMAGE_SIZE}")

        start_time = time.time()

        # 调用图片生成API
        response = client.images.generate(
            model=IMAGE_MODEL,
            prompt=prompt_info["prompt"],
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
                img_path = os.path.join(OUTPUT_DIR, prompt_info['filename'])

                with open(img_path, 'wb') as f:
                    for chunk in img_response.iter_content(1024):
                        f.write(chunk)

                print(f"✅ 图片已保存: {img_path}")
                print(f"📊 文件大小: {os.path.getsize(img_path) / 1024:.1f} KB")
                return img_path
            else:
                print(f"❌ 下载失败，状态码: {img_response.status_code}")
                return None

        else:
            print("\n❌ 错误：响应中没有图片数据")
            return None

    except openai.APIError as e:
        print(f"\n❌ API错误: {e}")
        return None

    except Exception as e:
        print(f"\n❌ 未知错误: {e}")
        import traceback
        traceback.print_exc()
        return None


def batch_generate():
    """批量生成所有图片"""

    print("\n")
    print("█" * 80)
    print("█" + " " * 68 + "█")
    print("█" + "  批量生成AI产品经理工作成果汇报图片（老板版-最终版）".center(66) + "█")
    print("█" + " " * 68 + "█")
    print("█" * 80)
    print()

    print(f"📋 总计: {len(IMAGE_PROMPTS)} 张图片")
    print(f"📁 输出目录: {OUTPUT_DIR}")
    print()

    # 统计
    success_count = 0
    failed_count = 0

    # 依次生成
    for i, prompt_info in enumerate(IMAGE_PROMPTS, 1):
        print(f"\n[{i}/{len(IMAGE_PROMPTS)}] 处理: {prompt_info['name']}")

        if generate_image(prompt_info):
            success_count += 1
        else:
            failed_count += 1

        # 间隔，避免请求过快
        if i < len(IMAGE_PROMPTS):
            print("\n⏱️  等待5秒后处理下一个...")
            time.sleep(5)

    # 总结
    print("\n" + "=" * 80)
    print("📊 生成总结")
    print("=" * 80)
    print(f"✅ 成功: {success_count} 张")
    print(f"❌ 失败: {failed_count} 张")
    print(f"📁 输出目录: {OUTPUT_DIR}")
    print("=" * 80)


if __name__ == "__main__":
    try:
        batch_generate()
    except KeyboardInterrupt:
        print("\n\n⚠️ 用户中断")
    except Exception as e:
        print(f"\n\n❌ 错误: {str(e)}")
        import traceback
        traceback.print_exc()
