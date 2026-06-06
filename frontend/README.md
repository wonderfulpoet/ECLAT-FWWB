# BallCarrier ReID Frontend

## 本地启动

```bash
npm install
cp .env.example .env.local
npm run dev
```

## 环境变量

### 直接访问远程后端

```env
VITE_API_BASE_URL=http://YOUR_SERVER_IP:8000
VITE_ASSET_BASE_URL=http://YOUR_SERVER_IP:8000
```

### 本地 Vite 代理远程后端

```env
VITE_API_BASE_URL=/
VITE_ASSET_BASE_URL=/
VITE_DEV_PROXY_TARGET=http://YOUR_SERVER_IP:8000
```

## 页面说明

- `/`：项目概览首页，首次进入先播放信封展开动画
- `/demo`：推理可视化页面
- “示例演示”按钮始终保留，用于无后端时展示完整交互
- “开始推理”默认只调用真实后端，不再自动回退 mock
