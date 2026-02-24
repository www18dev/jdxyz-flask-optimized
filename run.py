# -*- coding: utf-8 -*-
"""
优化版Flask应用：添加错误处理和输入验证
"""

import jiedaoxyz as jdxyz
import os
from flask import Flask, request, jsonify
import logging

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# 获取GeoJSON文件路径（支持相对路径和绝对路径）
SOURCE_PATH = os.path.dirname(os.path.abspath(__file__))
GEO_JSON_PATH = os.path.join(SOURCE_PATH, "芝罘区.json")

@app.route('/print')
def get_street():
    """获取街道信息的API端点"""
    try:
        # 获取参数
        p1 = request.args.get('p1')
        p2 = request.args.get('p2')
        
        # 参数验证
        if p1 is None or p2 is None:
            return jsonify({"error": "缺少参数: 需要p1(经度)和p2(纬度)"}), 400
        
        # 查询街道
        street = jdxyz.jiedao(GEO_JSON_PATH, p1, p2)
        
        if street is None:
            return jsonify({"street": "未找到对应街道", "longitude": p1, "latitude": p2}), 404
        
        logger.info(f"查询成功: ({p1}, {p2}) -> {street}")
        return street
        
    except ValueError as e:
        logger.error(f"参数错误: {str(e)}")
        return jsonify({"error": str(e)}), 400
    except FileNotFoundError as e:
        logger.error(f"文件错误: {str(e)}")
        return jsonify({"error": "服务配置错误，请联系管理员"}), 500
    except RuntimeError as e:
        logger.error(f"运行时错误: {str(e)}")
        return jsonify({"error": "服务暂时不可用"}), 500
    except Exception as e:
        logger.error(f"未知错误: {str(e)}")
        return jsonify({"error": "服务器内部错误"}), 500

@app.route('/health')
def health_check():
    """健康检查接口"""
    try:
        # 检查GeoJSON文件是否存在
        if os.path.exists(GEO_JSON_PATH):
            return jsonify({"status": "healthy", "message": "服务正常运行"})
        else:
            return jsonify({"status": "unhealthy", "message": "GeoJSON文件缺失"}), 503
    except Exception as e:
        return jsonify({"status": "unhealthy", "message": str(e)}), 503

@app.route('/')
def help():
    """帮助页面"""
    return """
    <h2>经纬度坐标确定归属街道服务</h2>
    <p><strong>使用方法:</strong></p>
    <ul>
        <li>GET /print?p1=经度&p2=纬度</li>
        <li>示例: /print?p1=121.39&p2=37.52</li>
    </ul>
    <p><strong>健康检查:</strong></p>
    <ul>
        <li>GET /health</li>
    </ul>
    """

if __name__ == '__main__':
    # 开发模式运行
    app.run(host='0.0.0.0', port=8080, debug=True)