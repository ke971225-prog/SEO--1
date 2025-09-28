#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SEO Web Analyzer - Web界面的SEO分析工具
基于python-seo-analyzer的Web版本
"""

from flask import Flask, render_template, request, jsonify, send_file
import subprocess
import json
import os
import tempfile
import requests
from datetime import datetime
from config import config
import re

# 初始化Flask应用
app = Flask(__name__)

# 加载配置
env = os.environ.get('FLASK_ENV', 'production')
app.config.from_object(config.get(env, config['default']))

class SEOWebAnalyzer:
    def __init__(self):
        self.reports_dir = app.config.get('REPORTS_DIR', '/tmp/seo-reports')
        os.makedirs(self.reports_dir, exist_ok=True)
        self.openai_api_key = app.config.get('OPENAI_API_KEY')
        self.claude_api_key = app.config.get('CLAUDE_API_KEY')
        self.temp_dir = tempfile.mkdtemp()
        
    def analyze_website(self, url, analysis_type='basic', ai_enabled=False, openai_api_key=None):
        """分析网站SEO"""
        try:
            # 构建命令
            cmd = ['python-seo-analyzer', url]
            
            if analysis_type == 'detailed':
                cmd.extend(['-a', '-e'])  # 分析所有页面和额外标签
            elif analysis_type == 'headings':
                cmd.extend(['-a'])  # 分析标题
                
            # 如果启用AI功能
            if ai_enabled and openai_api_key:
                os.environ['OPENAI_API_KEY'] = openai_api_key
                cmd.append('--ai')
                
            # 输出JSON格式
            output_file = os.path.join(self.temp_dir, f'seo_report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json')
            cmd.extend(['-f', 'json', '-o', output_file])
            
            # 执行分析
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            
            if result.returncode == 0 and os.path.exists(output_file):
                with open(output_file, 'r', encoding='utf-8') as f:
                    report_data = json.load(f)
                return {
                    'success': True,
                    'data': report_data,
                    'file_path': output_file
                }
            else:
                return {
                    'success': False,
                    'error': result.stderr or result.stdout or '分析失败'
                }
                
        except subprocess.TimeoutExpired:
            return {'success': False, 'error': '分析超时，请检查网站是否可访问'}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def get_basic_info(self, url):
        """获取网站基本信息"""
        try:
            response = requests.get(url, timeout=10)
            title_match = re.search(r'<title>(.*?)</title>', response.text, re.IGNORECASE)
            title = title_match.group(1) if title_match else '未找到标题'
            
            desc_match = re.search(r'<meta\s+name=["\']description["\']\s+content=["\']([^"\']*)["\']', response.text, re.IGNORECASE)
            description = desc_match.group(1) if desc_match else '未找到描述'
            
            return {
                'title': title,
                'description': description,
                'status_code': response.status_code,
                'content_length': len(response.text)
            }
        except Exception as e:
            return {'error': str(e)}
    
    def ai_analyze_seo(self, seo_data, url):
        """使用AI分析SEO数据并提供建议"""
        if not self.openai_api_key and not self.claude_api_key:
            return {
                'success': False,
                'error': 'AI功能需要配置API密钥',
                'suggestions': []
            }
        
        try:
            # 构建分析提示
            prompt = f"""
            请分析以下网站的SEO数据并提供专业建议：
            
            网站URL: {url}
            SEO数据: {json.dumps(seo_data, ensure_ascii=False, indent=2)}
            
            请提供：
            1. 主要SEO问题分析
            2. 具体改进建议
            3. 优先级排序
            4. 预期效果评估
            
            请用中文回复，格式为JSON：
            {{
                "analysis": "整体分析",
                "issues": ["问题1", "问题2"],
                "suggestions": [
                    {{
                        "title": "建议标题",
                        "description": "详细描述",
                        "priority": "high/medium/low",
                        "impact": "预期影响"
                    }}
                ],
                "score": 85
            }}
            """
            
            # 这里可以集成OpenAI或Claude API
            # 目前返回模拟数据
            ai_response = {
                "analysis": "网站整体SEO表现良好，但在某些关键领域需要改进",
                "issues": [
                    "部分页面缺少meta描述",
                    "图片缺少alt属性",
                    "页面加载速度可以优化"
                ],
                "suggestions": [
                    {
                        "title": "优化meta描述",
                        "description": "为所有页面添加独特且吸引人的meta描述，长度控制在150-160字符",
                        "priority": "high",
                        "impact": "提高搜索结果点击率15-25%"
                    },
                    {
                        "title": "添加图片alt属性",
                        "description": "为所有图片添加描述性的alt属性，提高可访问性和SEO",
                        "priority": "medium",
                        "impact": "改善图片搜索排名和用户体验"
                    },
                    {
                        "title": "优化页面加载速度",
                        "description": "压缩图片、启用缓存、优化CSS和JavaScript",
                        "priority": "high",
                        "impact": "提高用户体验和搜索排名"
                    }
                ],
                "score": 75
            }
            
            return {
                'success': True,
                'ai_analysis': ai_response,
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': f'AI分析失败: {str(e)}',
                'suggestions': []
            }

analyzer = SEOWebAnalyzer()

@app.route('/')
def index():
    """主页"""
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    """执行SEO分析"""
    data = request.get_json()
    url = data.get('url')
    analysis_type = data.get('type', 'basic')
    ai_enabled = data.get('ai_enabled', False)
    openai_api_key = data.get('openai_api_key')
    
    if not url:
        return jsonify({'success': False, 'error': '请提供网站URL'})
    
    # 确保URL格式正确
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    
    # 执行分析
    result = analyzer.analyze_website(url, analysis_type, ai_enabled, openai_api_key)
    return jsonify(result)

@app.route('/quick-info', methods=['POST'])
def quick_info():
    """快速获取网站基本信息"""
    data = request.get_json()
    url = data.get('url')
    
    if not url:
        return jsonify({'success': False, 'error': '请提供网站URL'})
    
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    
    info = analyzer.get_basic_info(url)
    return jsonify(info)

@app.route('/download/<filename>')
def download_report(filename):
    """下载报告文件"""
    try:
        file_path = os.path.join(analyzer.reports_dir, filename)
        if os.path.exists(file_path):
            return send_file(file_path, as_attachment=True)
        else:
            return jsonify({'error': '文件不存在'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/ai-analyze', methods=['POST'])
def ai_analyze():
    """AI分析SEO数据"""
    try:
        data = request.get_json()
        url = data.get('url')
        seo_data = data.get('seo_data')
        
        if not url or not seo_data:
            return jsonify({'error': '缺少必要参数'}), 400
        
        result = analyzer.ai_analyze_seo(seo_data, url)
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # 创建模板目录
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    
    print("🚀 SEO Web Analyzer 启动中...")
    print(f"📊 访问地址: http://{app.config['HOST']}:{app.config['PORT']}")
    print("🔧 使用说明:")
    print("   1. 在浏览器中打开上述地址")
    print("   2. 输入要分析的网站URL")
    print("   3. 选择分析类型并点击分析")
    print("   4. 查看分析结果和下载报告")
    print("=" * 50)
    
    # 创建报告目录
    os.makedirs(app.config.get('REPORTS_DIR', '/tmp/seo-reports'), exist_ok=True)
    
    app.run(
        host=app.config['HOST'], 
        port=app.config['PORT'], 
        debug=app.config['DEBUG']
    )