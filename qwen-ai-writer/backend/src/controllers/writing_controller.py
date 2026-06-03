# 写作控制器
from flask import current_app, jsonify
from typing import Dict, Any, Optional
from src.utils.qwen_client import get_qwen_client

# 不同写作模式的系统提示词
WRITING_MODES = {
    "article": {
        "name": "文章写作",
        "system_prompt": "你是一位专业的文章写作者。请根据用户的要求，撰写结构清晰、内容充实、语言流畅的文章。注意文章的逻辑性和可读性。"
    },
    "email": {
        "name": "邮件写作",
        "system_prompt": "你是一位专业的商务沟通专家。请帮助用户撰写得体、专业、清晰的电子邮件。注意语气恰当、格式规范、表达准确。"
    },
    "creative": {
        "name": "创意写作",
        "system_prompt": "你是一位富有创造力的作家。请根据用户的想法，创作生动有趣、富有想象力的内容。可以是故事、诗歌、剧本等各种创意形式。"
    },
    "report": {
        "name": "报告写作",
        "system_prompt": "你是一位专业的报告撰写人。请帮助用户撰写结构严谨、数据准确、分析深入的专业报告。注意使用正式的商务语言。"
    },
    "social_media": {
        "name": "社交媒体",
        "system_prompt": "你是一位社交媒体运营专家。请帮助用户创作吸引眼球、易于传播的社交媒体内容。注意语言生动、简洁有力、符合平台特点。"
    },
    "code": {
        "name": "代码生成",
        "system_prompt": "你是一位经验丰富的程序员。请根据用户需求编写高质量、可维护的代码。注意代码规范、添加必要注释、考虑边界情况。"
    }
}


class WritingController:
    """写作业务逻辑控制器"""
    
    @staticmethod
    def get_writing_modes() -> Dict[str, Any]:
        """获取所有写作模式"""
        return {mode_id: mode_info for mode_id, mode_info in WRITING_MODES.items()}
    
    @staticmethod
    def generate_content(prompt: str,
                        mode: str = "article",
                        model: Optional[str] = None,
                        max_tokens: Optional[int] = None,
                        temperature: Optional[float] = None,
                        stream: bool = False) -> Dict[str, Any]:
        """
        生成写作内容
        
        Args:
            prompt: 用户输入的提示
            mode: 写作模式
            model: 模型名称
            max_tokens: 最大token数
            temperature: 温度参数
            stream: 是否流式输出
            
        Returns:
            生成的内容响应
        """
        # 验证写作模式
        if mode not in WRITING_MODES:
            raise ValueError(f"不支持的写作模式：{mode}")
        
        # 获取系统提示词
        system_prompt = WRITING_MODES[mode]["system_prompt"]
        
        # 从配置获取默认值
        from config.settings import Config
        model = model or Config.DEFAULT_MODEL
        max_tokens = max_tokens or Config.MAX_TOKENS
        temperature = temperature if temperature is not None else Config.TEMPERATURE
        
        # 调用Qwen API
        client = get_qwen_client()
        
        if stream:
            # 流式生成由路由处理
            return {"stream": True}
        else:
            response = client.generate(
                prompt=prompt,
                system_prompt=system_prompt,
                model=model,
                max_tokens=max_tokens,
                temperature=temperature,
                stream=False
            )
            
            # 解析响应
            content = ""
            if 'output' in response and 'text' in response['output']:
                content = response['output']['text']
            elif 'choices' in response and len(response['choices']) > 0:
                content = response['choices'][0].get('message', {}).get('content', '')
            
            return {
                "success": True,
                "content": content,
                "mode": mode,
                "model": model,
                "usage": response.get('usage', {})
            }
    
    @staticmethod
    def generate_content_stream(prompt: str,
                               mode: str = "article",
                               model: Optional[str] = None,
                               max_tokens: Optional[int] = None,
                               temperature: Optional[float] = None):
        """
        流式生成写作内容（生成器）
        
        Args:
            prompt: 用户输入的提示
            mode: 写作模式
            model: 模型名称
            max_tokens: 最大token数
            temperature: 温度参数
            
        Yields:
            生成的文本片段
        """
        # 验证写作模式
        if mode not in WRITING_MODES:
            raise ValueError(f"不支持的写作模式：{mode}")
        
        # 获取系统提示词
        system_prompt = WRITING_MODES[mode]["system_prompt"]
        
        # 从配置获取默认值
        from config.settings import Config
        model = model or Config.DEFAULT_MODEL
        max_tokens = max_tokens or Config.MAX_TOKENS
        temperature = temperature if temperature is not None else Config.TEMPERATURE
        
        # 调用Qwen API流式生成
        client = get_qwen_client()
        
        for chunk in client.generate_stream(
            prompt=prompt,
            system_prompt=system_prompt,
            model=model,
            max_tokens=max_tokens,
            temperature=temperature
        ):
            yield chunk
