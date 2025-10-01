"""
MoldingFlow AI 系统配置文件
"""
import os
from pathlib import Path

# 项目根目录
PROJECT_ROOT = Path(__file__).parent

# 数据配置
DATA_CONFIG = {
    "raw_data_path": PROJECT_ROOT / "data" / "raw",
    "processed_data_path": PROJECT_ROOT / "data" / "processed",
    "model_data_path": PROJECT_ROOT / "data" / "models",
    "cache_path": PROJECT_ROOT / "data" / "cache",
    
    # 数据格式
    "cad_formats": [".step", ".stp", ".iges", ".igs", ".stl"],
    "measurement_formats": [".csv", ".xlsx", ".h5"],
    "xray_formats": [".tiff", ".png", ".jpg", ".dcm"],
}

# 模型配置
MODEL_CONFIG = {
    # GNN模型参数
    "gnn": {
        "hidden_dim": 128,
        "num_layers": 4,
        "dropout": 0.1,
        "learning_rate": 0.001,
        "batch_size": 32,
        "max_epochs": 200,
    },
    
    # DNN模型参数
    "dnn": {
        "hidden_layers": [512, 256, 128, 64],
        "dropout": 0.2,
        "learning_rate": 0.0005,
        "batch_size": 64,
        "max_epochs": 150,
    },
    
    # 强化学习参数
    "rl": {
        "algorithm": "PPO",
        "learning_rate": 3e-4,
        "n_steps": 2048,
        "batch_size": 64,
        "n_epochs": 10,
        "gamma": 0.99,
        "gae_lambda": 0.95,
    }
}

# 制程参数范围
PROCESS_PARAMS = {
    "temperature": {
        "min": 150.0,  # °C
        "max": 200.0,
        "default": 175.0,
        "unit": "°C"
    },
    "pressure": {
        "min": 5.0,    # MPa
        "max": 15.0,
        "default": 10.0,
        "unit": "MPa"
    },
    "time": {
        "min": 60.0,   # seconds
        "max": 300.0,
        "default": 120.0,
        "unit": "s"
    },
    "viscosity": {
        "min": 100.0,  # Pa·s
        "max": 1000.0,
        "default": 500.0,
        "unit": "Pa·s"
    },
    "cte": {
        "min": 10.0,   # ppm/°C
        "max": 30.0,
        "default": 20.0,
        "unit": "ppm/°C"
    }
}

# 材料属性
MATERIAL_PROPERTIES = {
    "EMC_A": {
        "viscosity_base": 450.0,
        "cte_x": 18.5,
        "cte_y": 18.5,
        "cte_z": 65.0,
        "thermal_conductivity": 0.8,
        "density": 1850.0
    },
    "EMC_B": {
        "viscosity_base": 380.0,
        "cte_x": 16.2,
        "cte_y": 16.2,
        "cte_z": 58.0,
        "thermal_conductivity": 1.2,
        "density": 1920.0
    },
    "EMC_C": {
        "viscosity_base": 520.0,
        "cte_x": 20.8,
        "cte_y": 20.8,
        "cte_z": 72.0,
        "thermal_conductivity": 0.6,
        "density": 1780.0
    }
}

# Web服务配置
WEB_CONFIG = {
    "host": "0.0.0.0",
    "port": 8000,
    "debug": True,
    "cors_origins": ["http://localhost:3000", "http://127.0.0.1:3000"],
    "upload_max_size": 100 * 1024 * 1024,  # 100MB
    "static_path": PROJECT_ROOT / "web" / "static",
}

# 预测配置
PREDICTION_CONFIG = {
    "warpage_threshold": 50.0,  # μm
    "void_threshold": 0.05,     # 5%
    "mesh_resolution": 0.1,     # mm
    "prediction_timeout": 30,   # seconds
    "max_concurrent_predictions": 10,
}

# 优化配置
OPTIMIZATION_CONFIG = {
    "max_iterations": 100,
    "convergence_tolerance": 1e-6,
    "population_size": 50,
    "mutation_rate": 0.1,
    "crossover_rate": 0.8,
}

# 日志配置
LOGGING_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "file_path": PROJECT_ROOT / "logs" / "moldingflow.log",
    "max_file_size": 10 * 1024 * 1024,  # 10MB
    "backup_count": 5,
}

# 数据库配置
DATABASE_CONFIG = {
    "url": "sqlite:///./moldingflow.db",
    "echo": False,
    "pool_size": 10,
    "max_overflow": 20,
}

# GPU配置
GPU_CONFIG = {
    "use_gpu": True,
    "device": "cuda" if os.environ.get("CUDA_VISIBLE_DEVICES") else "cpu",
    "mixed_precision": True,
    "memory_fraction": 0.8,
}

# 缓存配置
CACHE_CONFIG = {
    "redis_url": "redis://localhost:6379/0",
    "default_timeout": 3600,  # 1 hour
    "max_memory": "256mb",
}