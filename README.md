# BallCarrier ReID Orange White Demo Suite

本套代码包含两部分：

- `frontend`：本地运行的 Vue 3 + Vite 前端
- `backend`：远程服务器运行的 FastAPI 封装示例

## 一、前端本地运行

```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

## 二、后端远程运行

```bash
cd backend
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 8000
```

## 三、推荐联调方式

### 方式 A：直接跨域

前端 `.env.local`

```env
VITE_API_BASE_URL=http://YOUR_SERVER_IP:8000
VITE_ASSET_BASE_URL=http://YOUR_SERVER_IP:8000
```

后端通过 `FRONTEND_ORIGINS` 放行本地前端地址。

### 方式 B：Vite 本地代理

前端 `.env.local`

```env
VITE_API_BASE_URL=/
VITE_ASSET_BASE_URL=/
VITE_DEV_PROXY_TARGET=http://YOUR_SERVER_IP:8000
```

这种方式通常不需要额外处理浏览器跨域。
