# 贡献指南

欢迎为 MoldingFlow AI 项目做出贡献！本指南将帮助您了解如何参与项目开发。

## 🎯 贡献方式

### 1. 报告问题
- 使用 [GitHub Issues](https://github.com/moldingflow/moldingflow-ai/issues) 报告bug或提出功能建议
- 提供详细的问题描述、复现步骤和预期行为

### 2. 代码贡献
- Fork 项目仓库
- 创建功能分支 (`git checkout -b feature/amazing-feature`)
- 提交更改 (`git commit -m 'Add some amazing feature'`)
- 推送到分支 (`git push origin feature/amazing-feature`)
- 创建 Pull Request

### 3. 文档改进
- 完善项目文档
- 添加使用示例
- 翻译文档

### 4. 测试和验证
- 编写测试用例
- 验证功能正确性
- 性能测试和优化

## 🏗️ 开发环境设置

### 前置要求
- Node.js 18+
- Python 3.9+
- Docker (可选)
- Git

### 环境搭建步骤

1. **克隆项目**
```bash
git clone https://github.com/moldingflow/moldingflow-ai.git
cd moldingflow-ai
```

2. **安装依赖**
```bash
# 安装根目录依赖
npm install

# 安装前端依赖
cd frontend && npm install

# 安装后端依赖
cd ../backend && npm install

# 安装AI模型依赖
cd ../ai_model
pip install -r requirements.txt
```

3. **启动开发服务器**
```bash
# 返回根目录
cd ..

# 启动所有服务
npm run dev
```

### Docker开发环境
```bash
# 使用Docker Compose启动开发环境
docker-compose --profile development up -d

# 查看日志
docker-compose logs -f moldingflow-dev
```

## 📝 代码规范

### 前端代码规范 (React)
- 使用函数组件和Hooks
- 遵循ESLint配置
- 使用TypeScript（可选）
- 组件命名使用PascalCase

### 后端代码规范 (Node.js)
- 使用ES6+语法
- 遵循RESTful API设计原则
- 错误处理统一规范
- 日志记录规范

### AI模型代码规范 (Python)
- 遵循PEP8规范
- 使用类型注解
- 文档字符串规范
- 模块化设计

### 提交信息规范
使用约定式提交格式：
```
类型(范围): 描述

正文

脚注
```

类型包括：
- `feat`: 新功能
- `fix`: bug修复
- `docs`: 文档更新
- `style`: 代码格式调整
- `refactor`: 代码重构
- `test`: 测试相关
- `chore`: 构建过程或辅助工具变动

## 🧪 测试规范

### 前端测试
```bash
# 运行前端测试
cd frontend && npm test

# 运行测试并生成覆盖率报告
npm run test:coverage
```

### 后端测试
```bash
# 运行后端测试
cd backend && npm test

# 运行API集成测试
npm run test:integration
```

### AI模型测试
```bash
# 运行模型测试
cd ai_model && python -m pytest

# 运行模型验证
python validate_model.py
```

## 🔧 开发流程

### 1. 功能开发流程
1. 创建功能分支
2. 编写测试用例
3. 实现功能代码
4. 运行测试
5. 代码审查
6. 合并到主分支

### 2. Bug修复流程
1. 创建bug修复分支
2. 编写重现测试
3. 修复bug
4. 验证修复
5. 更新相关文档

### 3. 发布流程
1. 版本号更新
2. 更新CHANGELOG
3. 创建发布分支
4. 构建和测试
5. 创建GitHub Release

## 📊 性能优化指南

### 前端性能
- 代码分割和懒加载
- 图片优化
- 缓存策略优化
- 3D渲染性能优化

### 后端性能
- 数据库查询优化
- API响应缓存
- 并发处理优化
- 内存使用优化

### AI模型性能
- 模型压缩和优化
- 推理速度优化
- 内存占用优化
- GPU加速优化

## 🔍 代码审查标准

### 代码质量
- 代码可读性
- 功能完整性
- 错误处理完善
- 性能考虑

### 测试覆盖
- 单元测试覆盖
- 集成测试覆盖
- 边界条件测试
- 错误场景测试

### 文档完善
- API文档更新
- 使用示例添加
- 配置说明完善
- 部署文档更新

## 🚀 部署和发布

### 开发环境部署
```bash
# 构建开发版本
npm run build:dev

# 使用Docker部署
docker-compose -f docker-compose.dev.yml up -d
```

### 生产环境部署
```bash
# 构建生产版本
npm run build

# 使用Docker部署
docker-compose -f docker-compose.prod.yml up -d
```

### 版本发布
1. 更新版本号
2. 更新CHANGELOG.md
3. 创建GitHub Release
4. 部署到生产环境

## 🤝 社区交流

### 沟通渠道
- **GitHub Issues**: 问题讨论和功能建议
- **Discord社区**: 实时技术交流
- **邮件列表**: 项目更新通知

### 行为准则
请遵守我们的[行为准则](CODE_OF_CONDUCT.md)，保持友好和尊重的交流环境。

## 📚 学习资源

### 技术文档
- [React官方文档](https://reactjs.org/docs)
- [Node.js官方文档](https://nodejs.org/docs)
- [TensorFlow官方文档](https://tensorflow.org/docs)
- [Three.js官方文档](https://threejs.org/docs)

### 相关项目
- [半导体封装仿真](https://github.com/semiconductor-simulation)
- [AI制造优化](https://github.com/ai-manufacturing)

## 🙏 致谢

感谢所有为项目做出贡献的开发者！您的每一份贡献都让项目变得更好。

---
*让我们一起用AI技术推动半导体制造业的智能化发展！* 🚀