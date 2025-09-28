# SEO Web Analyzer - GitHub 快速部署指南

## 📋 部署概述

由于VPS的SSH端口22被阻止，我们使用GitHub作为中转站来部署SEO Web Analyzer。

## 🚀 快速部署步骤

### 1. 创建GitHub仓库

1. 登录GitHub，创建新仓库（建议命名：`seo-web-analyzer`）
2. 设置为Public（方便VPS下载）

### 2. 上传代码到GitHub

在本地项目目录执行：

```bash
# 添加GitHub远程仓库（替换为你的仓库地址）
git remote add origin https://github.com/你的用户名/seo-web-analyzer.git

# 推送代码到GitHub
git push -u origin master
```

### 3. VPS部署

#### 方法1：一键自动部署（推荐）

在VPS上执行：

```bash
# 下载并运行自动部署脚本
curl -sSL https://raw.githubusercontent.com/你的用户名/seo-web-analyzer/master/deploy_from_github.sh | sudo bash
```

#### 方法2：手动部署

```bash
# 1. 更新系统
sudo apt update && sudo apt upgrade -y

# 2. 安装依赖
sudo apt install -y python3 python3-pip python3-venv git

# 3. 克隆代码
cd /opt
sudo git clone https://github.com/你的用户名/seo-web-analyzer.git
cd seo-web-analyzer

# 4. 设置Python环境
sudo python3 -m venv venv
sudo ./venv/bin/pip install -r requirements.txt

# 5. 配置服务
sudo cp seo_web_analyzer.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable seo_web_analyzer
sudo systemctl start seo_web_analyzer

# 6. 配置防火墙
sudo ufw allow 5000
sudo ufw --force enable
```

## 🔗 访问应用

部署完成后，通过以下地址访问：

- **主要地址**: `http://你的VPS_IP:5000`
- **健康检查**: `http://你的VPS_IP:5000/health`

## 📊 管理命令

```bash
# 查看服务状态
sudo systemctl status seo_web_analyzer

# 重启服务
sudo systemctl restart seo_web_analyzer

# 查看日志
sudo journalctl -u seo_web_analyzer -f

# 更新代码
cd /opt/seo-web-analyzer
sudo git pull origin master
sudo systemctl restart seo_web_analyzer
```

## 🔧 配置AI功能

编辑配置文件：

```bash
sudo nano /opt/seo-web-analyzer/config.py
```

添加你的API密钥：

```python
# AI服务配置
OPENAI_API_KEY = "你的OpenAI API密钥"
CLAUDE_API_KEY = "你的Claude API密钥"
```

重启服务：

```bash
sudo systemctl restart seo_web_analyzer
```

## 🛠️ 故障排除

### 常见问题

1. **端口被占用**
   ```bash
   sudo netstat -tlnp | grep :5000
   sudo kill -9 进程ID
   ```

2. **权限问题**
   ```bash
   sudo chown -R www-data:www-data /opt/seo-web-analyzer
   sudo chmod +x /opt/seo-web-analyzer/seo_web_analyzer.py
   ```

3. **依赖安装失败**
   ```bash
   sudo ./venv/bin/pip install --upgrade pip
   sudo ./venv/bin/pip install -r requirements.txt --force-reinstall
   ```

## 📞 支持

如果遇到问题，请检查：

1. 系统日志：`sudo journalctl -u seo_web_analyzer -n 50`
2. 防火墙状态：`sudo ufw status`
3. 端口监听：`sudo netstat -tlnp | grep :5000`

---

**注意**: 请将上述命令中的 `你的用户名` 和 `你的VPS_IP` 替换为实际值。