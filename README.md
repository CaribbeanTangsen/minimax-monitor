# MiniMax 用量监控

实时监控 MiniMax API 各模型配额使用情况的可视化 Dashboard。

![Dashboard](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Framework](https://img.shields.io/badge/FastAPI-0.100+-green.svg)

## 功能

- 实时显示所有模型的 API 配额使用情况
- 本周期 / 本周 双维度统计
- 进度条颜色提示（绿色 < 80%，红色 >= 80%）
- 自动每 5 秒刷新
- 深色主题，护眼美观

## 快速开始

> 建议将项目克隆到/opt 否则请修改minimax-monitor.service 中的脚本地址

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置 API Key

**方式一：环境变量（推荐，用于 Docker）**
```bash
export API_KEY="your-api-key-here"
```

**方式二：配置文件**
```bash
cp config.py.example config.py
# 编辑 config.py，填入你的 API Key
```

### 3. 启动服务

**方式一：直接运行**
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

**方式二：使用启动脚本**
```bash
./start.sh
```

**方式三：systemd 服务（Linux）**

1. 编辑 `minimax-monitor.service`，修改 `WorkingDirectory` 和 `ExecStart` 路径
2. 复制到系统服务目录：
```bash
sudo cp minimax-monitor.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable minimax-monitor
sudo systemctl start minimax-monitor
```

**方式四：Docker**

```bash
# 构建镜像
docker build -t minimax-monitor .

# 运行容器
docker run -d -p 8000:8000 -e API_KEY="your-api-key-here" minimax-monitor
```

### 4. 打开浏览器

访问 http://localhost:8000

## 项目结构

```
.
├── main.py                   # FastAPI 后端
├── config.py                 # API 密钥配置（需从 config.py.example 创建）
├── config.py.example         # 配置文件模板
├── Dockerfile                # Docker 部署文件
├── start.sh                  # 启动脚本
├── minimax-monitor.service   # systemd 服务文件（Linux）
├── templates/
│   └── index.html            # Dashboard 前端页面
└── static/
    └── style.css             # 样式文件
```

## API 接口

| 路径 | 方法 | 说明 |
|------|------|------|
| `/` | GET | Dashboard 页面 |
| `/api/usage` | GET | 返回所有模型的用量数据 JSON |

## 配置说明

API Key 可以通过环境变量或配置文件设置：

**方式一：环境变量（优先，推荐用于 Docker）**
```bash
export API_KEY="your-api-key-here"
```

**方式二：配置文件**
```bash
cp config.py.example config.py
# 编辑 config.py，填入你的 API Key
```

`config.py` 内容：

```python
API_KEY = "your-api-key-here"
```

## 环境要求

- Python 3.9+
- FastAPI
- Uvicorn
