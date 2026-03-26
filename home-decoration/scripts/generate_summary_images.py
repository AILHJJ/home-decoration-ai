#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成AI产品经理工作总结配图
使用灵芽AI图片生成API
"""

import openai
import requests
import json
import os
import time
import sys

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
OUTPUT_DIR = "D:\\your-mcp-proxy\\AITY_VIP\\home-decoration\\job\\配图"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 图片配置
IMAGE_MODEL = "gpt-image-1"  # 使用gpt-image-1替代dall-e-3
IMAGE_SIZE = "1024x1024"
QUALITY = "standard"

# 5张图片的提示词
IMAGE_PROMPTS = [
    {
        "name": "01-核心成果总览图",
        "filename": "01-核心成果总览.png",
        "prompt": """
专业商务信息图，展示AI产品经理年度工作核心成果

布局：中央大标题，四周四个关键数据模块

【顶部标题区】
大标题：2025年度AI应用工作总结
副标题：向AI产品经理转型的能力证明

【中央核心数据（最大字体）】
月收入 22.5万+ （金色/橙色，突出显示）
累计营收 50万+ （金色/橙色）
周活用户 150万+ （蓝色）
访问量 1406万+ （蓝色）

【左上角：商业价值】
- alpha智赢：月入10-12万
- 通达信MCP：预估12.5万/月

【右上角：用户规模】
- alpha智赢：92万周活
- 问小达：58万周活
- 总访问量1406万+

【左下角：产品落地】
- 3个核心商业项目
- 18个Agent赋能产品

【右下角：技术能力】
- Prompt → RAG → Agent → Workflow → MCP → Skill
- 智能体框架演进（自研→LangChain→LangGraph）

【配色方案】
- 背景：深蓝色渐变（#1a237e到#0d47a1）
- 核心数据：金色/橙色（#FFD700、#FF9800）
- 用户数据：亮蓝色（#2196F3、#42A5F5）
- 文字：白色（#FFFFFF）

【风格】
- 现代商务风格
- 数据可视化清晰
- 扁平化设计
- 专业、简洁、有力

【技术要求】
- 1024x1024分辨率
- 照片级渲染质量
- 中文文字清晰无乱码（使用UTF-8编码）
- 色彩准确，对比度适中
        """
    },

    {
        "name": "02-三个核心项目对比图",
        "filename": "02-三个核心项目对比.png",
        "prompt": """
三栏对比卡片图，展示三个核心AI产品项目

布局：横向三栏，每栏一个项目

【左栏：alpha智赢（指标平台）】
标题：alpha智赢（指标平台）
副标题：商业化成功案例

关键数据（大字突出）：
- 月收入：10-12万元
- 5个月营收：50万+
- 周活：92万
- 访问量：1086万

我的角色：产品经理
图标：💰 金色钱币图标

【中栏：问小达AI对话版本】
标题：问小达AI对话版本
副标题：用户规模最大

关键数据（大字突出）：
- 周活：58万
- 访问量：320万
- 7个金融垂直领域tool
- 券商意向用户

我的角色：产品经理 + 智能体设计师
图标：🤖 机器人图标

【右栏：通达信MCP平台】
标题：通达信MCP平台
副标题：从0到1独立开发

关键数据（大字突出）：
- 3日调用：25万次
- 月收益预估：12.5万
- 年化潜力：150万
- 上架主流云平台

我的角色：独立开发者
图标：🚀 火箭图标

【配色方案】
- 背景：白色到浅蓝色渐变（#FFFFFF到#E3F2FD）
- 卡片背景：白色（#FFFFFF），带阴影
- 标题：深蓝色（#1976D2）
- 数据文字：金色/橙色（#FF9800）
- 副标题：灰色（#757575）

【风格】
- 现代卡片式设计
- 数据清晰突出
- 三栏平衡布局
- 专业、简洁、易读

【技术要求】
- 1024x1024分辨率
- 照片级渲染质量
- 中文文字清晰无乱码
- 卡片阴影效果明显
        """
    },

    {
        "name": "03-AI技术全周期演进图",
        "filename": "03-AI技术全周期演进.png",
        "prompt": """
流程演进图，展示AI应用全周期技术路径

布局：从左到右的流程图，用箭头连接各个阶段

【流程图主体】
大标题：AI应用全周期技术路径
副标题：完整的AI能力演进路线

【6个阶段，从左到右用箭头连接】

1️⃣ Prompt（提示词工程）
- System Prompt设计
- Few-shot Prompting
- Chain-of-Thought推理
- ReAct框架
图标：💬 对话框
颜色：蓝色（#2196F3）

↓ 箭头向右

2️⃣ RAG（检索增强生成）
- 知识库问答Agent
- 向量检索
- 文档向量化
- 检索增强生成
图标：📚 书本
颜色：青色（#00BCD4）

↓ 箭头向右

3️⃣ Agent（智能体）
- 18个Agent产品落地
- 智能体调度
- A2A (agent to agent)
图标：🤖 机器人
颜色：绿色（#4CAF50）

↓ 箭头向右

4️⃣ Workflow（工作流）
- Dify工作流编排
- 复杂业务流程设计
- 多步骤流程自动化
图标：⚙️ 齿轮
颜色：橙色（#FF9800）

↓ 箭头向右

5️⃣ MCP（模型上下文协议）
- 通达信MCP平台
- 标准化工具集成
- 云平台上架
图标：🔌 插头
颜色：紫色（#9C27B0）

↓ 箭头向右

6️⃣ Skill（技能应用）
- OpenAI Skills应用探索
- 产品经理Skills
- 编程Skills、运营Skills
图标：⭐ 星星
颜色：粉色（#E91E63）

【配色方案】
- 背景：白色（#FFFFFF）
- 阶段卡片：对应颜色，带圆角
- 箭头：深灰色（#424242）
- 文字：深灰色（#212121）
- 标题：深蓝色（#1565C0）

【风格】
- 流程图清晰
- 箭头连接明确
- 色彩丰富但不杂乱
- 专业、逻辑性强

【技术要求】
- 1024x1024分辨率
- 照片级渲染质量
- 中文文字清晰无乱码
- 流程线清晰
        """
    },

    {
        "name": "04-智能体框架演进图",
        "filename": "04-智能体框架演进.png",
        "prompt": """
时间线演进图，展示智能体调度框架的技术选型历程

布局：横向时间线，三个阶段从左到右

【大标题】
智能体调度框架演进
副标题：主导技术选型与落地

【阶段1：自研框架】
时间：2025年初
卡片内容：
- 探索智能体调度逻辑
- 发现循环和轮次过多问题
- 设计人工介入提示机制
图标：🔧 工具
颜色：灰色（#9E9E9E）

【阶段2：LangChain】
时间：2025年Q2
卡片内容：
- 尝试使用LangChain框架
- 评估可行性
- 对比不同框架优劣
图标：🔍 放大镜
颜色：浅蓝色（#B3E5FC）

【阶段3：LangGraph】
时间：2025年Q3-Q4（最终选择）
卡片内容：
- 主导技术选型决策
- 确定LangGraph作为核心框架
- 与开发团队协作完成落地
- 实现问小达3.0与skill融合
- A2A多智能体灵活切换
图标：✅ 对勾
颜色：绿色（#4CAF50）

【落地成果】
问小达AI对话版本：
- AI写指标
- AI下单
- AI盯盘
- 多智能体灵活切换

【我的主导作用】（突出显示）
- 主导技术选型决策
- 从实践中总结经验
- 与开发团队协作

【配色方案】
- 背景：白色到浅绿色渐变（#FFFFFF到#E8F5E9）
- 阶段卡片：对应颜色（灰→浅蓝→绿）
- 成功部分：亮绿色（#4CAF50），大字突出
- 主导作用：金色/橙色（#FF9800）
- 文字：深灰色（#212121）

【风格】
- 时间线清晰
- 演进过程明确
- 突出主导作用
- 专业、有说服力

【技术要求】
- 1024x1024分辨率
- 照片级渲染质量
- 中文文字清晰无乱码
- 时间线连接清晰
        """
    },

    {
        "name": "05-商业价值数据图",
        "filename": "05-商业价值数据.png",
        "prompt": """
数据可视化图，展示商业化成果

布局：中央核心数据 + 四周支撑数据

【中央核心数据（最大最突出）】
大字：月收入 22.5万+
副标题：月收入构成
两个饼图或柱状图：
- alpha智赢：10-12万
- MCP预估：12.5万

【上方：累计营收】
标题：5个月累计营收
大字：50万+

【左下方：用户规模】
标题：用户规模
两个数据：
- 周活：150万+（alpha智赢92万 + 问小达58万）
- 访问量：1406万+（alpha智赢1086万 + 问小达320万）
图标：👥 用户图标

【右下方：增长潜力】
标题：增长潜力
数据：
- MCP年化潜力：150万
- alpha智赢：稳定月入10-12万
图标：📈 增长曲线

【底部：商业化里程碑】
时间线：
- 2025年10月：alpha智赢上线
- 2025年11月：推出算力包
- 2025年11-12月：营收30万
- 2026年1-3月：月入10-12万
- 2025年4月：MCP平台启动
- 2025年至今：MCP生态建设

【配色方案】
- 背景：深蓝色到紫色渐变（#1a237e到#7B1FA2）
- 核心数据：金色/橙色（#FFD700、#FF9800），大字
- 次要数据：亮蓝色（#2196F3、#42A5F5）
- 里程碑：白色（#FFFFFF）
- 文字：白色（#FFFFFF）

【风格】
- 数据可视化清晰
- 商务专业风格
- 数据突出
- 有冲击力、有说服力

【技术要求】
- 1024x1024分辨率
- 照片级渲染质量
- 中文文字清晰无乱码
- 数据图表清晰准确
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
            revised_prompt = response.data[0].revised_prompt if hasattr(response.data[0], 'revised_prompt') else None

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
    print("█" + "  批量生成AI产品经理工作总结配图".center(66) + "█")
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
