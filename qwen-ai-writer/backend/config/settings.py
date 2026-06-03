# Flask应用配置
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """应用配置类"""
    # Flask配置
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    # Qwen API配置
    QWEN_API_KEY = os.getenv('QWEN_API_KEY', '')
    QWEN_API_URL = os.getenv('QWEN_API_URL', 'https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation')
    
    # 模型配置
    DEFAULT_MODEL = 'qwen-max'
    MAX_TOKENS = 2048
    TEMPERATURE = 0.7
    
    # CORS配置
    CORS_ORIGINS = os.getenv('CORS_ORIGINS', 'http://localhost:3000').split(',')
    
    # 请求限制
    MAX_REQUESTS_PER_MINUTE = 60
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB
