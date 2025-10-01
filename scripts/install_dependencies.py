#!/usr/bin/env python3
"""
MoldingFlow AI 系统依赖安装脚本
"""

import os
import subprocess
import sys
from pathlib import Path

def install_python_dependencies():
    """安装Python依赖"""
    print("安装Python依赖...")
    requirements_file = Path("backend") / "requirements.txt"
    if requirements_file.exists():
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", str(requirements_file)], check=True)
        print("Python依赖安装完成")
    else:
        print("requirements.txt 文件不存在")

if __name__ == "__main__":
    print("开始安装系统依赖...")
    install_python_dependencies()
    print("依赖安装完成！")
