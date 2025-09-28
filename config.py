# -*- coding: utf-8 -*-
"""
SEO Web Analyzer 配置文件
"""

import os

class Config:
    """应用配置类"""
    
    # Flask配置
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'seo-analyzer-secret-key-2024'
    
    # 服务器配置
    HOST = '0.0.0.0'  # 允许外部访问
    PORT = 5000
    DEBUG = False
    
    # AI API配置 (可选)
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
    CLAUDE_API_KEY = os.environ.get('CLAUDE_API_KEY')
    
    # SEO分析配置
    MAX_ANALYSIS_TIME = 300  # 最大分析时间(秒)
    ALLOWED_DOMAINS = []  # 空列表表示允许所有域名
    
    # 报告存储配置
    REPORTS_DIR = '/tmp/seo-reports'
    MAX_REPORTS = 100  # 最大保存报告数量
    
    # 安全配置
    RATE_LIMIT = {
        'requests_per_minute': 10,
        'requests_per_hour': 100
    }

class DevelopmentConfig(Config):
    """开发环境配置"""
    DEBUG = True
    HOST = '127.0.0.1'

class ProductionConfig(Config):
    """生产环境配置"""
    DEBUG = False
    
# 配置映射
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': ProductionConfig
}