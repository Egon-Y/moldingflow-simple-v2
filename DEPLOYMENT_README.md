# MoldingFlow AI 系统部署包

## 项目结构
```
moldingflow-deployment/
├── frontend/           # 前端文件
│   ├── index.html     # 前端主页面
│   └── vite.config.js # Vite配置
├── backend/           # 后端API
│   ├── simple_server.py # FastAPI服务器
│   └── requirements.txt # Python依赖
├── ai_models/        # AI模型代码
│   ├── predictor.py      # 翘曲预测模型
│   ├── rl_optimizer.py   # 强化学习优化器
│   ├── dnn_model.py      # 深度神经网络模型
│   ├── gnn_model.py      # 图神经网络模型
│   └── training_pipeline.py # 训练流水线
├── config/           # 配置文件
│   ├── config.py         # 系统配置
│   ├── docker-compose.yml # Docker编排
│   ├── Dockerfile        # Docker镜像
│   └── .gitignore        # Git忽略规则
├── docs/            # 文档
│   ├── README.md        # 项目说明
│   └── CONTRIBUTING.md  # 贡献指南
└── scripts/         # 部署脚本
    ├── start_server.py      # 启动脚本
    └── install_dependencies.py # 依赖安装
```

## 快速开始

### 1. 安装依赖
```bash
cd scripts
python install_dependencies.py
```

### 2. 启动系统
```bash
cd scripts  
python start_server.py
```

### 3. 访问应用
- 前端界面: http://localhost:8080
- 后端API: http://localhost:8000

## 技术栈
- **前端**: HTML + JavaScript (Vite构建)
- **后端**: Python FastAPI
- **AI模型**: PyTorch + 强化学习
- **部署**: Docker支持

## API接口
- `GET /health` - 健康检查
- `POST /predict` - 翘曲预测
- `POST /optimize` - 参数优化

## 注意事项
1. 确保Python 3.8+环境
2. 建议使用虚拟环境
3. 首次运行会自动安装依赖
