# 写作相关API路由
from flask import Blueprint, request, jsonify, Response, stream_with_context
from src.controllers.writing_controller import WritingController
import json

writing_bp = Blueprint('writing', __name__, url_prefix='/api/writing')


@writing_bp.route('/modes', methods=['GET'])
def get_writing_modes():
    """获取所有写作模式"""
    try:
        modes = WritingController.get_writing_modes()
        return jsonify({
            "success": True,
            "data": modes
        }), 200
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@writing_bp.route('/generate', methods=['POST'])
def generate_content():
    """生成写作内容（非流式）"""
    try:
        data = request.get_json()
        
        if not data or 'prompt' not in data:
            return jsonify({
                "success": False,
                "error": "缺少必要参数：prompt"
            }), 400
        
        prompt = data['prompt']
        mode = data.get('mode', 'article')
        model = data.get('model')
        max_tokens = data.get('max_tokens')
        temperature = data.get('temperature')
        stream = data.get('stream', False)
        
        # 验证prompt不为空
        if not prompt.strip():
            return jsonify({
                "success": False,
                "error": "提示内容不能为空"
            }), 400
        
        result = WritingController.generate_content(
            prompt=prompt,
            mode=mode,
            model=model,
            max_tokens=max_tokens,
            temperature=temperature,
            stream=stream
        )
        
        return jsonify(result), 200
        
    except ValueError as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@writing_bp.route('/generate/stream', methods=['POST'])
def generate_content_stream():
    """生成写作内容（流式输出）"""
    try:
        data = request.get_json()
        
        if not data or 'prompt' not in data:
            return jsonify({
                "success": False,
                "error": "缺少必要参数：prompt"
            }), 400
        
        prompt = data['prompt']
        mode = data.get('mode', 'article')
        model = data.get('model')
        max_tokens = data.get('max_tokens')
        temperature = data.get('temperature')
        
        # 验证prompt不为空
        if not prompt.strip():
            return jsonify({
                "success": False,
                "error": "提示内容不能为空"
            }), 400
        
        def generate():
            try:
                for chunk in WritingController.generate_content_stream(
                    prompt=prompt,
                    mode=mode,
                    model=model,
                    max_tokens=max_tokens,
                    temperature=temperature
                ):
                    # 发送SSE格式数据
                    yield f"data: {json.dumps({'content': chunk}, ensure_ascii=False)}\n\n"
                
                # 发送结束标记
                yield "data: [DONE]\n\n"
                
            except Exception as e:
                # 发送错误信息
                yield f"data: {json.dumps({'error': str(e)}, ensure_ascii=False)}\n\n"
        
        return Response(
            stream_with_context(generate()),
            mimetype='text/event-stream',
            headers={
                'Cache-Control': 'no-cache',
                'Connection': 'keep-alive',
                'X-Accel-Buffering': 'no'
            }
        )
        
    except ValueError as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@writing_bp.route('/health', methods=['GET'])
def health_check():
    """健康检查接口"""
    return jsonify({
        "success": True,
        "status": "healthy",
        "service": "Qwen AI Writer API"
    }), 200
