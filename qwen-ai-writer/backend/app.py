# Flask应用主入口
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, jsonify
from flask_cors import CORS
from config.settings import Config


def create_app(config_class=Config):
    """创建Flask应用实例"""
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # 配置CORS
    CORS(app, origins=app.config['CORS_ORIGINS'])
    
    # 注册蓝图
    from src.routes.writing_routes import writing_bp
    app.register_blueprint(writing_bp)
    
    # 全局错误处理
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            "success": False,
            "error": "接口不存在"
        }), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({
            "success": False,
            "error": "服务器内部错误"
        }), 500
    
    # 根路由
    @app.route('/')
    def index():
        return jsonify({
            "success": True,
            "message": "欢迎使用 Qwen AI Writer API",
            "version": "1.0.0",
            "endpoints": {
                "writing_modes": "/api/writing/modes",
                "generate": "/api/writing/generate",
                "generate_stream": "/api/writing/generate/stream",
                "health": "/api/writing/health"
            }
        })
    
    # 配置日志
    if app.config['DEBUG']:
        app.logger.setLevel('DEBUG')
    else:
        app.logger.setLevel('INFO')
    
    app.logger.info("Qwen AI Writer API 启动成功")
    
    return app


if __name__ == '__main__':
    app = create_app()
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=app.config['DEBUG']
    )
