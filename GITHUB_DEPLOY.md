# GitHub部署指南 🚀

通过GitHub仓库部署SEO Web Analyzer到VPS的完整指南。

## 📋 部署流程概览

```
本地代码 → GitHub仓库 → VPS自动部署 → 运行服务
```

## 🔧 准备工作

### 1. 创建GitHub仓库

1. **登录GitHub** - 访问 [github.com](https://github.com)
2. **创建新仓库**
   - 点击右上角 "+" → "New repository"
   - 仓库名称: `seo-web-analyzer`
   - 设置为 Public（方便部署）
   - 不要初始化README（我们已经有了）

### 2. 本地Git配置

```bash
# 在项目目录下初始化Git
git init

# 添加远程仓库（替换YOUR_USERNAME为您的GitHub用户名）
git remote add origin https://github.com/YOUR_USERNAME/seo-web-analyzer.git

# 添加所有文件
git add .

# 提交代码
git commit -m "Initial commit: SEO Web Analyzer"

# 推送到GitHub
git push -u origin main
```

## 🚀 一键部署到VPS

### 方法1: 自动部署脚本

在VPS上执行以下命令：

```bash
# 下载并执行部署脚本
curl -sSL https://raw.githubusercontent.com/YOUR_USERNAME/seo-web-analyzer/main/deploy_from_github.sh | bash
```

### 方法2: 自定义仓库部署

如果您的仓库地址不同：

```bash
# 下载部署脚本
curl -sSL https://raw.githubusercontent.com/YOUR_USERNAME/seo-web-analyzer/main/deploy_from_github.sh -o deploy.sh

# 给脚本执行权限
chmod +x deploy.sh

# 执行部署（替换为您的仓库地址）
./deploy.sh https://github.com/YOUR_USERNAME/your-repo-name.git
```

## 📝 手动部署步骤

如果自动脚本失败，可以手动执行以下步骤：

### 1. 连接到VPS

```bash
ssh root@YOUR_VPS_IP
```

### 2. 安装依赖

```bash
# Ubuntu/Debian
apt update && apt install -y python3 python3-pip python3-venv git

# CentOS/RHEL
yum update -y && yum install -y python3 python3-pip git
```

### 3. 克隆代码

```bash
# 创建项目目录
mkdir -p /opt/seo-analyzer
cd /opt/seo-analyzer

# 克隆GitHub仓库
git clone https://github.com/YOUR_USERNAME/seo-web-analyzer.git .
```

### 4. 设置Python环境

```bash
# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 5. 配置服务

```bash
# 创建systemd服务文件
sudo tee /etc/systemd/system/seo-analyzer.service > /dev/null <<EOF
[Unit]
Description=SEO Web Analyzer
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/opt/seo-analyzer
Environment=PATH=/opt/seo-analyzer/venv/bin
ExecStart=/opt/seo-analyzer/venv/bin/python seo_web_analyzer.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# 启用并启动服务
sudo systemctl daemon-reload
sudo systemctl enable seo-analyzer
sudo systemctl start seo-analyzer
```

### 6. 配置防火墙

```bash
# Ubuntu/Debian (ufw)
sudo ufw allow 5000

# CentOS/RHEL (firewalld)
sudo firewall-cmd --permanent --add-port=5000/tcp
sudo firewall-cmd --reload
```

## 🔄 更新部署

### 自动更新脚本

创建更新脚本 `/opt/seo-analyzer/update.sh`:

```bash
#!/bin/bash
cd /opt/seo-analyzer
git pull origin main
source venv/bin/activate
pip install -r requirements.txt
sudo systemctl restart seo-analyzer
echo "更新完成！"
```

使用方法：
```bash
chmod +x /opt/seo-analyzer/update.sh
/opt/seo-analyzer/update.sh
```

### 手动更新

```bash
cd /opt/seo-analyzer
git pull origin main
source venv/bin/activate
pip install -r requirements.txt
sudo systemctl restart seo-analyzer
```

## 🔧 管理命令

```bash
# 查看服务状态
sudo systemctl status seo-analyzer

# 启动服务
sudo systemctl start seo-analyzer

# 停止服务
sudo systemctl stop seo-analyzer

# 重启服务
sudo systemctl restart seo-analyzer

# 查看日志
sudo journalctl -u seo-analyzer -f

# 查看最近的日志
sudo journalctl -u seo-analyzer --since "1 hour ago"
```

## 🌐 访问应用

部署成功后，通过以下地址访问：

- **外网访问**: `http://YOUR_VPS_IP:5000`
- **本地访问**: `http://localhost:5000`

## ⚙️ 配置AI功能

### 1. 设置OpenAI API密钥

```bash
# 编辑配置文件
nano /opt/seo-analyzer/config.py

# 或设置环境变量
echo 'export OPENAI_API_KEY="your-api-key-here"' >> ~/.bashrc
source ~/.bashrc

# 重启服务
sudo systemctl restart seo-analyzer
```

### 2. 验证AI功能

访问网页界面，完成基础分析后，应该能看到"AI智能分析"按钮。

## 🔒 安全配置

### 1. 配置HTTPS (推荐)

使用Nginx反向代理和Let's Encrypt证书：

```bash
# 安装Nginx
sudo apt install nginx  # Ubuntu/Debian
sudo yum install nginx  # CentOS/RHEL

# 配置Nginx
sudo tee /etc/nginx/sites-available/seo-analyzer > /dev/null <<EOF
server {
    listen 80;
    server_name YOUR_DOMAIN.com;
    
    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
    }
}
EOF

# 启用站点
sudo ln -s /etc/nginx/sites-available/seo-analyzer /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx

# 安装SSL证书
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d YOUR_DOMAIN.com
```

### 2. 防火墙配置

```bash
# 只开放必要端口
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow ssh
sudo ufw allow 'Nginx Full'
sudo ufw enable
```

## 🐛 故障排除

### 常见问题

1. **服务启动失败**
   ```bash
   sudo journalctl -u seo-analyzer --no-pager
   ```

2. **端口被占用**
   ```bash
   sudo netstat -tlnp | grep :5000
   sudo kill -9 PID
   ```

3. **权限问题**
   ```bash
   sudo chown -R root:root /opt/seo-analyzer
   sudo chmod +x /opt/seo-analyzer/seo_web_analyzer.py
   ```

4. **Python依赖问题**
   ```bash
   cd /opt/seo-analyzer
   source venv/bin/activate
   pip install --upgrade pip
   pip install -r requirements.txt --force-reinstall
   ```

### 日志查看

```bash
# 实时查看应用日志
sudo journalctl -u seo-analyzer -f

# 查看Nginx日志
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log

# 查看系统日志
sudo dmesg | tail
```

## 📊 性能优化

### 1. 系统优化

```bash
# 增加文件描述符限制
echo "* soft nofile 65536" >> /etc/security/limits.conf
echo "* hard nofile 65536" >> /etc/security/limits.conf

# 优化内核参数
echo "net.core.somaxconn = 65536" >> /etc/sysctl.conf
sysctl -p
```

### 2. 应用优化

在 `config.py` 中调整配置：

```python
class Config:
    # 增加工作进程
    WORKERS = 4
    
    # 调整超时时间
    REQUEST_TIMEOUT = 60
    
    # 启用缓存
    CACHE_ENABLED = True
```

## 🔄 备份与恢复

### 备份脚本

```bash
#!/bin/bash
BACKUP_DIR="/backup/seo-analyzer"
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR
tar -czf $BACKUP_DIR/seo-analyzer_$DATE.tar.gz /opt/seo-analyzer
echo "备份完成: $BACKUP_DIR/seo-analyzer_$DATE.tar.gz"
```

### 恢复步骤

```bash
# 停止服务
sudo systemctl stop seo-analyzer

# 恢复文件
tar -xzf /backup/seo-analyzer/seo-analyzer_YYYYMMDD_HHMMSS.tar.gz -C /

# 启动服务
sudo systemctl start seo-analyzer
```

---

🎉 **恭喜！您已成功通过GitHub部署SEO Web Analyzer！**

如有问题，请查看项目的 [Issues](https://github.com/YOUR_USERNAME/seo-web-analyzer/issues) 页面。