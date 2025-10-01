# 多阶段构建：前端构建阶段
FROM node:18-alpine AS frontend-builder

# 设置工作目录
WORKDIR /app/frontend

# 复制前端依赖文件
COPY frontend/package*.json ./

# 安装前端依赖
RUN npm ci --only=production

# 复制前端源代码
COPY frontend/ ./

# 构建前端应用
RUN npm run build

# 多阶段构建：后端构建阶段  
FROM node:18-alpine AS backend-builder

# 设置工作目录
WORKDIR /app/backend

# 复制后端依赖文件
COPY backend/package*.json ./

# 安装后端依赖
RUN npm ci --only=production

# 复制后端源代码
COPY backend/ ./

# 多阶段构建：AI模型阶段
FROM python:3.9-slim AS ai-model

# 设置工作目录
WORKDIR /app/ai_model

# 复制AI模型依赖文件
COPY ai_model/requirements.txt ./

# 安装Python依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制AI模型代码
COPY ai_model/ ./

# 最终运行时镜像
FROM node:18-alpine AS runtime

# 安装系统依赖
RUN apk add --no-cache python3 py3-pip && \
    ln -sf python3 /usr/bin/python

# 创建非root用户
RUN addgroup -g 1001 -S nodejs && \
    adduser -S moldingflow -u 1001

# 设置工作目录
WORKDIR /app

# 从构建阶段复制文件
COPY --from=frontend-builder /app/frontend/dist ./frontend/dist
COPY --from=backend-builder /app/backend ./backend
COPY --from=ai-model /app/ai_model ./ai_model

# 复制根目录文件
COPY package*.json ./
COPY start.sh ./
COPY data/ ./data/

# 安装生产依赖
RUN npm ci --only=production

# 创建必要的目录
RUN mkdir -p logs ai_model/saved_models && \
    chown -R moldingflow:nodejs /app

# 切换到非root用户
USER moldingflow

# 暴露端口
EXPOSE 3001

# 健康检查
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:3001/api/health || exit 1

# 启动应用
CMD ["./start.sh"]