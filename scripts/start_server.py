#!/usr/bin/env python3
"""
MoldingFlow AI 系统启动脚本
"""

import os
import sys
from pathlib import Path

# 添加项目路径到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root / "backend"))
sys.path.insert(0, str(project_root / "ai_models"))

def start_backend():
    """启动后端API服务器"""
    print("启动后端API服务器...")
    os.system("cd backend && python simple_server.py")

def start_frontend():
    """启动前端服务器"""
    print("启动前端服务器...")
    # 如果没有npm，使用Python内置HTTP服务器
    os.system("cd frontend && python -m http.server 8080")

if __name__ == "__main__":
    print("MoldingFlow AI 系统启动中...")
    start_backend()
