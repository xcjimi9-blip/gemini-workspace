"""DeepSeek API 零依赖客户端封装与连通性自测脚本。"""

import json
import os
import sys
import urllib.error
import urllib.request


DEEPSEEK_ENDPOINT = "https://api.deepseek.com/chat/completions"


def chat_completion(
    messages: list[dict[str, str]],
    model: str = "deepseek-chat",
    temperature: float = 0.2,
    max_tokens: int = 2048,
    timeout: int = 60,
) -> str:
    """使用标准库调用 DeepSeek Chat Completions 接口并返回文本内容。"""
    api_key = os.environ.get("DEEPSEEK_API_KEY")
    if not api_key:
        raise RuntimeError("未检测到环境变量 DEEPSEEK_API_KEY，请先完成配置。")

    payload = json.dumps(
        {
            "model": model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        },
        ensure_ascii=False,
    ).encode("utf-8")

    req = urllib.request.Request(
        DEEPSEEK_ENDPOINT,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"DeepSeek HTTP {exc.code}: {detail}") from exc

    return (data["choices"][0]["message"]["content"] or "").strip()


def test_connection() -> str:
    """发送最小请求验证 DeepSeek API 连通性。"""
    return chat_completion(
        messages=[
            {"role": "system", "content": "你是一个简洁的测试助手。"},
            {"role": "user", "content": "请只回复：OK"},
        ],
        temperature=0,
        max_tokens=10,
    )


if __name__ == "__main__":
    try:
        reply = test_connection()
        print(f"DeepSeek API 连通性测试成功，模型返回: {reply}")
    except Exception as exc:
        print(f"DeepSeek API 连通性测试失败: {exc}", file=sys.stderr)
        sys.exit(1)
