# SmartFan 2.0 部署说明

## 整合方案：单服务部署

### 项目结构

```
SmartFan2_GitHub/
├── backend/
│   ├── app.py                 # Flask 主应用
│   ├── requirements.txt       # Python 依赖
│   └── static/                # 前端静态文件（已整合）
│       ├── index.html
│       ├── css/
│       │   └── style.css
│       └── js/
│           └── app.js
├── frontend/                  # 原始前端目录（保留）
├── Procfile                   # Render 部署配置
├── render.yaml               # Render 服务配置
└── .env.example              # 环境变量示例
```

### 本地开发

1. **安装依赖**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **启动服务器**
   ```bash
   python app.py
   ```

3. **访问应用**
   - 打开浏览器访问：http://localhost:5000
   - API 文档：http://localhost:5000/api/status

### Render 平台部署

#### 自动部署（推荐）

1. **连接 GitHub 仓库**
   - 访问 [Render Dashboard](https://dashboard.render.com/)
   - 点击 "New +" → "Web Service"
   - 连接你的 GitHub 仓库

2. **配置服务**
   - **Name**: smartfan-2
   - **Environment**: Python
   - **Build Command**: `pip install -r backend/requirements.txt`
   - **Start Command**: `cd backend && gunicorn -w 2 -b 0.0.0.0:$PORT app:app`
   - **Plan**: Free（免费套餐）

3. **环境变量**
   Render 会自动从 `render.yaml` 读取配置，无需手动设置。

#### 手动部署

```bash
# 安装 Render CLI（可选）
npm install -g @render-cloud/cli

# 或使用 Git 自动部署
git push origin main
```

### 配置说明

#### Procfile
```yaml
web: cd backend && gunicorn -w 2 -b 0.0.0.0:$PORT app:app
```
- 定义 Web 服务启动命令
- 使用 gunicorn 作为 WSGI 服务器
- 2 个工作进程处理并发请求

#### render.yaml
```yaml
services:
  - type: web
    name: smartfan-2
    env: python
    buildCommand: pip install -r backend/requirements.txt
    startCommand: cd backend && gunicorn -w 2 -b 0.0.0.0:$PORT app:app
    plan: free
    region: oregon
    branch: main
```

#### .env.example
```bash
PORT=5000
FLASK_DEBUG=false
BACKEND_URL=http://localhost:5000
```
- **本地开发**：复制为 `.env` 并修改
- **生产环境**：Render 会自动设置 `PORT` 环境变量

### API 端点

| 端点 | 方法 | 描述 |
|------|------|------|
| `/` | GET | 前端页面 |
| `/api/status` | GET | 系统状态 |
| `/api/history` | GET | 传感器历史数据 |
| `/api/fan/recommendation` | GET | AI 档位推荐 |
| `/api/fan/command` | POST | 创建风扇指令 |
| `/api/fan/command` | GET | 获取待执行指令 |
| `/api/fan/command/ack` | POST | 确认指令执行 |
| `/api/fan/mode` | GET/POST | 控制模式切换 |

### ESP32 配置

ESP32 需要配置后端地址：

```cpp
// 本地开发
const char* BACKEND_URL = "http://localhost:5000";

// Render 部署
const char* BACKEND_URL = "https://smartfan-2.onrender.com";
```

### 常见问题

#### 1. 本地启动失败
```bash
# 检查 Python 版本
python --version  # 需要 3.8+

# 检查依赖
pip install -r backend/requirements.txt
```

#### 2. 端口被占用
```bash
# Windows
netstat -ano | findstr :5000

# 修改 .env 中的 PORT 值
PORT=5001
```

#### 3. Render 部署失败
- 检查 `backend/requirements.txt` 路径是否正确
- 查看 Render Dashboard 的 Build Logs
- 确保 `backend/app.py` 在同一目录层级

#### 4. 前端无法加载
- 检查 `app.py` 中的 `static_folder` 配置
- 确认 `index.html` 存在于 `backend/static/`
- 浏览器开发者工具查看网络请求

### 安全建议

1. **不要提交 `.env` 文件**
   - `.env` 已包含在 `.gitignore` 中
   - 使用 `.env.example` 作为模板

2. **生产环境配置**
   - 设置 `FLASK_DEBUG=false`
   - 使用 HTTPS（Render 自动提供）
   - 限制 CORS 来源（如需要）

3. **API 密钥**
   - 如需 API 认证，将密钥存储在环境变量
   - 不要在代码中硬编码敏感信息

### 监控和维护

#### 查看日志
```bash
# Render Dashboard → Logs
# 或使用 Render CLI
render logs tail
```

#### 重启服务
```bash
# Render Dashboard → Restart
# 或重新部署
git push origin main
```

### 下一步

1. ✅ 本地测试部署
2. ⏳ Render 平台部署
3. ⏳ ESP32 配置更新
4. ⏳ 监控和性能优化

---

**更新日期**: 2026-11-29
**版本**: 1.0.0
