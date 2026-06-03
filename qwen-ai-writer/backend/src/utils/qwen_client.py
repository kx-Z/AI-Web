# Qwen API客户端
import requests
import json
from flask import current_app
from typing import Generator, Optional, Dict, Any

class QwenClient:
    """通义千问API客户端"""
    
    def __init__(self, api_key: str, api_url: str):
        self.api_key = api_key
        self.api_url = api_url
        self.headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }
    
    def generate(self, 
                 prompt: str, 
                 system_prompt: str = "",
                 model: str = "qwen-max",
                 max_tokens: int = 2048,
                 temperature: float = 0.7,
                 stream: bool = False) -> Dict[str, Any]:
        """
        生成文本内容
        
        Args:
            prompt: 用户输入
            system_prompt: 系统提示词
            model: 模型名称
            max_tokens: 最大token数
            temperature: 温度参数
            stream: 是否流式输出
            
        Returns:
            生成的文本响应
        """
        messages = []
        
        if system_prompt:
            messages.append({
                "role": "system",
                "content": system_prompt
            })
        
        messages.append({
            "role": "user",
            "content": prompt
        })
        
        payload = {
            "model": model,
            "input": {
                "messages": messages
            },
            "parameters": {
                "max_tokens": max_tokens,
                "temperature": temperature,
                "result_format": "message"
            }
        }
        
        if stream:
            payload["parameters"]["incremental_output"] = True
        
        try:
            response = requests.post(
                self.api_url,
                headers=self.headers,
                json=payload,
                timeout=60
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            current_app.logger.error(f"Qwen API请求失败: {str(e)}")
            raise Exception(f"AI服务调用失败: {str(e)}")
    
    def generate_stream(self,
                       prompt: str,
                       system_prompt: str = "",
                       model: str = "qwen-max",
                       max_tokens: int = 2048,
                       temperature: float = 0.7) -> Generator[str, None, None]:
        """
        流式生成文本内容
        
        Args:
            prompt: 用户输入
            system_prompt: 系统提示词
            model: 模型名称
            max_tokens: 最大token数
            temperature: 温度参数
            
        Yields:
            生成的文本片段
        """
        messages = []
        
        if system_prompt:
            messages.append({
                "role": "system",
                "content": system_prompt
            })
        
        messages.append({
            "role": "user",
            "content": prompt
        })
        
        payload = {
            "model": model,
            "input": {
                "messages": messages
            },
            "parameters": {
                "max_tokens": max_tokens,
                "temperature": temperature,
                "result_format": "message",
                "incremental_output": True
            },
            "stream": True
        }
        
        try:
            response = requests.post(
                self.api_url,
                headers=self.headers,
                json=payload,
                timeout=60,
                stream=True
            )
            response.raise_for_status()
            
            for line in response.iter_lines():
                if line:
                    line = line.decode('utf-8')
                    if line.startswith('data:'):
                        data = line[5:].strip()
                        if data and data != '[DONE]':
                            try:
                                json_data = json.loads(data)
                                if 'output' in json_data and 'text' in json_data['output']:
                                    yield json_data['output']['text']
                                elif 'choices' in json_data:
                                    for choice in json_data['choices']:
                                        if 'delta' in choice and 'content' in choice['delta']:
                                            yield choice['delta']['content']
                            except json.JSONDecodeError:
                                continue
                                
        except requests.exceptions.RequestException as e:
            current_app.logger.error(f"Qwen API流式请求失败: {str(e)}")
            raise Exception(f"AI服务调用失败: {str(e)}")


def get_qwen_client() -> QwenClient:
    """获取Qwen客户端实例"""
    from config.settings import Config
    return QwenClient(
        api_key=Config.QWEN_API_KEY,
        api_url=Config.QWEN_API_URL
    )
