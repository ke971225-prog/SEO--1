#!/bin/bash

# SEO Web Analyzer - GitHub自动部署脚本
# 使用方法: curl -sSL https://raw.githubusercontent.com/YOUR_USERNAME/seo-web-analyzer/main/deploy_from_github.sh | bash

set -e  # 遇到错误立即退出

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 日志函数
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# 检查是否为root用户
check_root() {
    if [[ $EUID -eq 0 ]]; then
        log_warning "检测到root用户，建议创建专用用户运行应用"
    fi
}

# 检测操作系统
detect_os() {
    if [[ -f /etc/os-release ]]; then
        . /etc/os-release
        OS=$NAME
        VER=$VERSION_ID
    else
        log_error "无法检测操作系统版本"
        exit 1
    fi
    log_info "检测到操作系统: $OS $VER"
}

# 安装系统依赖
install_dependencies() {
    log_info "正在安装系统依赖..."
    
    if [[ "$OS" == *"Ubuntu"* ]] || [[ "$OS" == *"Debian"* ]]; then
        apt update
        apt install -y python3 python3-pip python3-venv git curl wget
    elif [[ "$OS" == *"CentOS"* ]] || [[ "$OS" == *"Red Hat"* ]]; then
        yum update -y
        yum install -y python3 python3-pip git curl wget
        # CentOS可能需要额外安装python3-venv
        python3 -m pip install virtualenv
    else
        log_warning "未识别的操作系统，尝试通用安装方法"
        # 尝试通用包管理器
        if command -v apt &> /dev/null; then
            apt update && apt install -y python3 python3-pip python3-venv git curl wget
        elif command -v yum &> /dev/null; then
            yum update -y && yum install -y python3 python3-pip git curl wget
        else
            log_error "无法安装依赖，请手动安装 python3, pip, git"
            exit 1
        fi
    fi
    
    log_success "系统依赖安装完成"
}

# 创建项目目录
create_project_dir() {
    PROJECT_DIR="/opt/seo-analyzer"
    log_info "创建项目目录: $PROJECT_DIR"
    
    if [[ -d "$PROJECT_DIR" ]]; then
        log_warning "项目目录已存在，正在备份..."
        mv "$PROJECT_DIR" "${PROJECT_DIR}.backup.$(date +%Y%m%d_%H%M%S)"
    fi
    
    mkdir -p "$PROJECT_DIR"
    cd "$PROJECT_DIR"
    log_success "项目目录创建完成"
}

# 从GitHub克隆代码
clone_repository() {
    log_info "正在从GitHub克隆代码..."
    
    # 这里需要替换为实际的GitHub仓库地址
    REPO_URL="https://github.com/YOUR_USERNAME/seo-web-analyzer.git"
    
    # 如果用户提供了自定义仓库地址
    if [[ -n "$1" ]]; then
        REPO_URL="$1"
    fi
    
    log_info "克隆仓库: $REPO_URL"
    
    if git clone "$REPO_URL" .; then
        log_success "代码克隆完成"
    else
        log_error "代码克隆失败，请检查网络连接和仓库地址"
        exit 1
    fi
}

# 设置Python虚拟环境
setup_python_env() {
    log_info "正在设置Python虚拟环境..."
    
    # 创建虚拟环境
    python3 -m venv venv
    
    # 激活虚拟环境
    source venv/bin/activate
    
    # 升级pip
    pip install --upgrade pip
    
    # 安装依赖
    if [[ -f "requirements.txt" ]]; then
        log_info "正在安装Python依赖..."
        pip install -r requirements.txt
        log_success "Python依赖安装完成"
    else
        log_warning "未找到requirements.txt，手动安装核心依赖"
        pip install flask requests beautifulsoup4 lxml
    fi
}

# 配置应用
configure_app() {
    log_info "正在配置应用..."
    
    # 创建配置文件
    if [[ ! -f "config.py" ]]; then
        cat > config.py << EOF
import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or '$(openssl rand -hex 32)'
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY') or ''
    AI_ENABLED = bool(OPENAI_API_KEY)
    
    # 服务器配置
    HOST = '0.0.0.0'
    PORT = 5000
    DEBUG = False
    
    # 分析配置
    MAX_CONTENT_LENGTH = 1024 * 1024  # 1MB
    REQUEST_TIMEOUT = 30
EOF
        log_success "配置文件创建完成"
    else
        log_info "配置文件已存在，跳过创建"
    fi
}

# 创建systemd服务
create_systemd_service() {
    log_info "正在创建systemd服务..."
    
    cat > /etc/systemd/system/seo-analyzer.service << EOF
[Unit]
Description=SEO Web Analyzer
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=$PROJECT_DIR
Environment=PATH=$PROJECT_DIR/venv/bin
ExecStart=$PROJECT_DIR/venv/bin/python seo_web_analyzer.py
Restart=always
RestartSec=10
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
EOF

    # 重新加载systemd配置
    systemctl daemon-reload
    systemctl enable seo-analyzer
    
    log_success "systemd服务创建完成"
}

# 配置防火墙
configure_firewall() {
    log_info "正在配置防火墙..."
    
    # 检查并配置ufw (Ubuntu/Debian)
    if command -v ufw &> /dev/null; then
        ufw allow 5000/tcp
        log_success "ufw防火墙规则已添加"
    # 检查并配置firewalld (CentOS/RHEL)
    elif command -v firewall-cmd &> /dev/null; then
        firewall-cmd --permanent --add-port=5000/tcp
        firewall-cmd --reload
        log_success "firewalld防火墙规则已添加"
    else
        log_warning "未检测到防火墙，请手动开放5000端口"
    fi
}

# 启动服务
start_service() {
    log_info "正在启动SEO分析服务..."
    
    systemctl start seo-analyzer
    
    # 检查服务状态
    if systemctl is-active --quiet seo-analyzer; then
        log_success "服务启动成功！"
    else
        log_error "服务启动失败，请检查日志: journalctl -u seo-analyzer -f"
        exit 1
    fi
}

# 显示部署信息
show_deployment_info() {
    # 获取服务器IP
    SERVER_IP=$(curl -s ifconfig.me 2>/dev/null || curl -s ipinfo.io/ip 2>/dev/null || echo "YOUR_SERVER_IP")
    
    echo ""
    echo "=========================================="
    log_success "🎉 SEO Web Analyzer 部署完成！"
    echo "=========================================="
    echo ""
    echo "📍 访问地址:"
    echo "   http://$SERVER_IP:5000"
    echo "   http://localhost:5000 (本地访问)"
    echo ""
    echo "🔧 管理命令:"
    echo "   启动服务: systemctl start seo-analyzer"
    echo "   停止服务: systemctl stop seo-analyzer"
    echo "   重启服务: systemctl restart seo-analyzer"
    echo "   查看状态: systemctl status seo-analyzer"
    echo "   查看日志: journalctl -u seo-analyzer -f"
    echo ""
    echo "📁 项目目录: $PROJECT_DIR"
    echo ""
    echo "⚙️  配置AI功能:"
    echo "   编辑配置: nano $PROJECT_DIR/config.py"
    echo "   设置API密钥: export OPENAI_API_KEY='your-key'"
    echo "   重启服务: systemctl restart seo-analyzer"
    echo ""
    echo "🔒 安全建议:"
    echo "   - 配置HTTPS证书"
    echo "   - 设置访问控制"
    echo "   - 定期更新系统"
    echo ""
    echo "=========================================="
}

# 主函数
main() {
    echo "🚀 开始部署 SEO Web Analyzer..."
    echo ""
    
    check_root
    detect_os
    install_dependencies
    create_project_dir
    clone_repository "$1"
    setup_python_env
    configure_app
    create_systemd_service
    configure_firewall
    start_service
    show_deployment_info
    
    log_success "部署完成！享受您的SEO分析工具吧！ 🎉"
}

# 执行主函数
main "$@"