# BallCarrier ReID Backend Wrapper

这个目录提供一个 FastAPI 封装示例，用于把远程服务器上的 TransReID 模型包装成前端可调用的接口。

## 目录放置建议

推荐把这个 `backend` 目录放到远程服务器上，并设置：

```bash
export TRANSREID_REPO=/root/autodl-tmp/bey/visual/TransReID
export TRANSREID_CONFIG=/root/autodl-tmp/bey/visual/TransReID/configs/BallShow/vit_transreid_stride.yml
export TRANSREID_WEIGHT=/root/autodl-tmp/bey/visual/TransReID/logs/BallShow_vit_transreid_stride/transformer_120.pth
export TRANSREID_CUDA_DEVICE=4
export FRONTEND_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
```

如果你的实际配置文件名不是 `vit_transreid_stride.yml`，直接把 `TRANSREID_CONFIG` 改成真实路径即可。

## 安装并启动

```bash
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 8000
```

## 接口

- `GET /api/health`
- `POST /api/reid/infer`
- `GET /static/query/{filename}`
- `GET /static/gallery/{filename}`

## 说明

- 服务启动时会预先读取 BallShow 的 gallery 集合并缓存特征。
- 前端上传 query 图像后，后端只做单张 query 的特征提取与 Top-K 检索。
- 如果上传的文件来自 query 目录，文件名中的 `xxx_cY.jpg` 会自动解析相机编号。
