# SEO Web Analyzer 🔍

一个功能强大的SEO网站分析工具，支持基础SEO检测和AI智能分析。

## ✨ 功能特性

### 🔧 基础SEO分析
- **页面标题检测** - 检查title标签的存在性和长度
- **Meta描述分析** - 验证meta description的完整性
- **关键词密度** - 分析页面关键词分布
- **标题结构** - 检查H1-H6标签的层次结构
- **图片优化** - 检测alt属性和图片SEO
- **链接分析** - 内链和外链的数量统计
- **页面性能** - 加载时间和响应速度
- **移动友好性** - 响应式设计检测

### 🤖 AI智能分析 (可选)
- **内容质量评估** - AI分析内容的SEO友好度
- **关键词建议** - 智能推荐相关关键词
- **优化建议** - 个性化的SEO改进方案
- **竞争分析** - 与同行网站的对比分析

### 📊 报告功能
- **HTML报告** - 详细的网页版分析报告
- **JSON数据** - 结构化的分析数据
- **PDF导出** - 专业的PDF报告（计划中）

## 🚀 快速开始

### 方法1: GitHub一键部署到VPS

```bash
# 在VPS上执行以下命令
curl -sSL https://raw.githubusercontent.com/YOUR_USERNAME/seo-web-analyzer/main/deploy_from_github.sh | bash
```

### 方法2: 手动部署

1. **克隆仓库**
```bash
git clone https://github.com/YOUR_USERNAME/seo-web-analyzer.git
cd seo-web-analyzer
```

2. **安装依赖**
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# 或 venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

3. **配置环境**
```bash
cp config.py.example config.py
# 编辑config.py，设置您的配置
```

4. **启动服务**
```bash
python seo_web_analyzer.py
```

## ⚙️ 配置说明

### 环境变量
```bash
export SECRET_KEY="your-secret-key"
export OPENAI_API_KEY="your-openai-api-key"  # 可选，用于AI功能
```

### 配置文件 (config.py)
```python
class Config:
    SECRET_KEY = 'your-secret-key-here'
    OPENAI_API_KEY = ''  # 留空则禁用AI功能
    HOST = '0.0.0.0'
    PORT = 5000
    DEBUG = False
```

## 🔧 系统要求

- **Python**: 3.7+
- **内存**: 最低512MB
- **存储**: 最低100MB
- **网络**: 需要访问外部网站进行分析

## 📦 依赖包

- Flask - Web框架
- requests - HTTP请求
- beautifulsoup4 - HTML解析
- lxml - XML/HTML解析器
- openai - AI功能（可选）

## 🌐 访问地址

部署成功后，通过以下地址访问：
- 本地: http://localhost:5000
- 服务器: http://YOUR_SERVER_IP:5000

## 🔒 安全建议

1. **防火墙配置** - 仅开放必要端口
2. **HTTPS配置** - 生产环境建议使用SSL
3. **API密钥保护** - 不要在代码中硬编码密钥
4. **访问控制** - 考虑添加用户认证

## 📝 使用示例

### 基础SEO分析
1. 打开网页界面
2. 输入要分析的网站URL
3. 点击"开始分析"
4. 查看详细的SEO报告

### AI智能分析
1. 配置OpenAI API密钥
2. 完成基础分析后
3. 点击"AI智能分析"
4. 获取AI优化建议

## 🛠️ 开发

### 本地开发
```bash
git clone https://github.com/YOUR_USERNAME/seo-web-analyzer.git
cd seo-web-analyzer
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export FLASK_ENV=development
python seo_web_analyzer.py
```

### 贡献代码
1. Fork 本仓库
2. 创建功能分支
3. 提交更改
4. 发起 Pull Request

## 📄 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件

## 🤝 支持

如有问题或建议，请：
1. 提交 [Issue](https://github.com/YOUR_USERNAME/seo-web-analyzer/issues)
2. 发起 [Discussion](https://github.com/YOUR_USERNAME/seo-web-analyzer/discussions)

## 🔄 更新日志

### v1.0.0 (2024-01-XX)
- ✅ 基础SEO分析功能
- ✅ AI智能分析集成
- ✅ 多格式报告导出
- ✅ 一键部署脚本

---

⭐ 如果这个项目对您有帮助，请给个Star支持一下！