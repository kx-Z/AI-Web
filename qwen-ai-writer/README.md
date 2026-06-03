# Qwen AI Writer - 前后端完整实现

基于通义千问(Qwen)大模型的AI写作平台，提供完整的Web界面和API服务。

## 项目结构

```
qwen-ai-writer/
├── frontend/          # React前端应用
│   └── src/
│       ├── components/    # UI组件
│       ├── pages/         # 页面组件
│       ├── services/      # API服务
│       └── styles/        # 样式文件
├── backend/           # Python Flask后端服务
│   └── src/
│       ├── routes/        # API路由
│       ├── controllers/   # 业务逻辑
│       ├── middleware/    # 中间件
│       └── utils/         # 工具函数
└── README.md
```

## 功能特性

- 📝 多种写作模式（文章、邮件、创意写作等）
- ✨ 实时流式输出
- 🎨 现代化UI界面
- 🔒 安全的API认证
- 📊 写作历史记录

## 快速开始

### 后端启动
```bash
cd backend
pip install -r requirements.txt
python app.py
```

### 前端启动
```bash
cd frontend
npm install
npm start
```

## 技术栈

**前端**: React 18, Axios, TailwindCSS
**后端**: Python Flask, Requests
**AI模型**: 通义千问Qwen API
