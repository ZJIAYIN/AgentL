"""
OpenAI API 调用示例
用于学习如何使用 openai 库请求云端大模型
"""

from openai import OpenAI

# 初始化客户端
# 方式1：使用环境变量 OPENAI_API_KEY（推荐，更安全）
# client = OpenAI()

# 方式2：直接传入 API Key（学习测试时使用）
# client = OpenAI(api_key="your-api-key-here")

# 方式3：使用第三方 API 服务（如阿里云百炼、DeepSeek等）
# client = OpenAI(
#     api_key="your-api-key",
#     base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"  # 阿里云百炼示例
# )


def chat_with_model():
    """基础对话示例"""
    client = OpenAI(
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
    )

    try:
        # 发起对话请求
        response = client.chat.completions.create(
            model="qwen3-vl-32b-thinking",  # 或其他可用的模型名称
            messages=[
                {"role": "system", "content": "你是一个乐于助人的AI助手。"},
                {"role": "user", "content": "你好！请用一句话介绍Python编程语言。"}
            ],
            temperature=0.7,  # 创意程度，0-2之间
            max_tokens=500    # 最大返回token数
        )

        # 打印结果
        print("=" * 50)
        print("模型回复：")
        print("=" * 50)
        print(response.choices[0].message.content)
        print("=" * 50)
        print(f"使用模型：{response.model}")
        print(f"Token消耗：{response.usage.total_tokens}")

    except Exception as e:
        print(f"请求出错：{e}")


def chat_with_stream():
    """流式输出示例 - 逐字显示效果"""
    client = OpenAI(
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
    )
    try:
        response = client.chat.completions.create(
            model="qwen3-vl-32b-thinking",
            messages=[
                {"role": "user", "content": "讲一个简短的笑话"}
            ],
            stream=True  # 开启流式输出
        )

        print("=" * 50)
        print("模型回复（流式）：")
        print("=" * 50)

        # 逐块读取流式响应
        for chunk in response:
            if chunk.choices[0].delta.content:
                print(chunk.choices[0].delta.content,end="",flush=True)

        print("\n" + "=" * 50)

    except Exception as e:
        print(f"请求出错：{e}")


def multi_turn_conversation():
    """多轮对话示例"""
    client = OpenAI(
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
    )
    # 维护对话历史
    messages = [
        {"role": "system", "content": "回答简洁的ai助手。"}
    ]

    print("开始多轮对话（输入 'quit' 退出）：")
    print("-" * 50)

    while True:
        user_input = input("\n你：")
        if user_input.lower() == 'quit':
            break

        # 添加用户消息到历史
        messages.append({"role": "user", "content": user_input})

        try:
            response = client.chat.completions.create(
                model="qwen3-vl-32b-thinking",
                messages=messages
            )

            assistant_reply = response.choices[0].message.content
            print(f"\nAI：{assistant_reply}")

            # 添加AI回复到历史，保持上下文
            messages.append({"role": "assistant", "content": assistant_reply})

        except Exception as e:
            print(f"请求出错：{e}")


if __name__ == "__main__":
    print("OpenAI API 调用示例")
    print("请选择要运行的示例：")
    print("1. 基础对话")
    print("2. 流式输出")
    print("3. 多轮对话")

    choice = input("\n请输入选项 (1/2/3): ").strip()

    if choice == "1":
        chat_with_model()
    elif choice == "2":
        chat_with_stream()
    elif choice == "3":
        multi_turn_conversation()
    else:
        print("无效选项，运行基础对话示例：")
        chat_with_model()
