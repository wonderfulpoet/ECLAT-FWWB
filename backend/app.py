import os
import re
import sys
import time
import uuid
from pathlib import Path
from typing import Dict, List, Tuple

import torch
import torch.nn.functional as F
import torchvision.transforms as T
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from PIL import Image

# ===== 1. 环境变量 =====
REPO_ROOT = Path(os.getenv('TRANSREID_REPO', '/root/autodl-tmp/bey/visual/TransReID')).resolve()
CONFIG_FILE = Path(os.getenv('TRANSREID_CONFIG', REPO_ROOT / 'configs/BallShow/vit_transreid_stride.yml')).resolve()
WEIGHT_FILE = Path(os.getenv('TRANSREID_WEIGHT', REPO_ROOT / 'logs/BallShow_vit_transreid_stride/transformer_120.pth')).resolve()
CUDA_DEVICE = os.getenv('TRANSREID_CUDA_DEVICE', '4')
FRONTEND_ORIGINS = [
    item.strip()
    for item in os.getenv('FRONTEND_ORIGINS', 'http://localhost:5173,http://127.0.0.1:5173').split(',')
    if item.strip()
]
UPLOAD_DIR = Path(os.getenv('REID_UPLOAD_DIR', REPO_ROOT / 'api_uploads' / 'query')).resolve()

os.environ['CUDA_VISIBLE_DEVICES'] = CUDA_DEVICE
sys.path.insert(0, str(REPO_ROOT))

from config import cfg  # noqa: E402
from datasets.ballshow import BallShow  # noqa: E402
from model import make_model  # noqa: E402


# ===== 2. 全局状态 =====
app = FastAPI(title='BallCarrier ReID API')
app.add_middleware(
    CORSMiddleware,
    allow_origins=FRONTEND_ORIGINS if FRONTEND_ORIGINS else ['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
)

STATE: Dict[str, object] = {
    'ready': False,
    'device': 'cpu',
    'model': None,
    'transform': None,
    'gallery_feats': None,
    'gallery_meta': [],
    'gallery_map': {},
    'cfg': None
}

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
FILENAME_PATTERN = re.compile(r'([\-\d]+)_c(\d)')


# ===== 3. 数据与模型初始化 =====
def load_cfg():
    cfg.defrost()
    cfg.merge_from_file(str(CONFIG_FILE))
    cfg.merge_from_list([
        'MODEL.DEVICE_ID', CUDA_DEVICE,
        'TEST.WEIGHT', str(WEIGHT_FILE)
    ])
    cfg.freeze()
    return cfg


def build_transform(config):
    return T.Compose([
        T.Resize(tuple(config.INPUT.SIZE_TEST)),
        T.ToTensor(),
        T.Normalize(mean=config.INPUT.PIXEL_MEAN, std=config.INPUT.PIXEL_STD)
    ])


class GalleryDataset(torch.utils.data.Dataset):
    def __init__(self, samples: List[Tuple[str, int, int, int]], transform):
        self.samples = samples
        self.transform = transform

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, index):
        img_path, pid, camid, viewid = self.samples[index]
        image = Image.open(img_path).convert('RGB')
        tensor = self.transform(image)
        return tensor, pid, camid, viewid, img_path


def collate_gallery(batch):
    imgs, pids, camids, viewids, paths = zip(*batch)
    return (
        torch.stack(imgs, dim=0),
        torch.tensor(pids, dtype=torch.int64),
        torch.tensor(camids, dtype=torch.int64),
        torch.tensor(viewids, dtype=torch.int64),
        list(paths)
    )


def parse_camid(filename: str) -> int:
    match = FILENAME_PATTERN.search(filename)
    if not match:
        return 0
    return max(int(match.group(2)) - 1, 0)


@torch.inference_mode()
def extract_feature(model, image_tensor: torch.Tensor, camids: torch.Tensor, viewids: torch.Tensor, device: torch.device):
    image_tensor = image_tensor.to(device)
    camids = camids.to(device)
    viewids = viewids.to(device)
    feat = model(image_tensor, cam_label=camids, view_label=viewids)
    feat = F.normalize(feat, dim=1, p=2)
    return feat


@torch.inference_mode()
def build_gallery_cache():
    config = load_cfg()
    dataset = BallShow(root=config.DATASETS.ROOT_DIR, verbose=False)

    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    model = make_model(config, num_class=dataset.num_train_pids, camera_num=dataset.num_train_cams, view_num=dataset.num_train_vids)
    model.load_param(config.TEST.WEIGHT)
    model.to(device)
    model.eval()

    transform = build_transform(config)
    gallery_dataset = GalleryDataset(dataset.gallery, transform)
    loader = torch.utils.data.DataLoader(
        gallery_dataset,
        batch_size=config.TEST.IMS_PER_BATCH,
        shuffle=False,
        num_workers=4,
        collate_fn=collate_gallery
    )

    gallery_feats = []
    gallery_meta = []
    gallery_map = {}

    for imgs, pids, camids, viewids, paths in loader:
        feats = extract_feature(model, imgs, camids, viewids, device)
        gallery_feats.append(feats)

        for pid, camid, path in zip(pids.tolist(), camids.tolist(), paths):
            path_obj = Path(path)
            meta = {
                'image_id': path_obj.stem,
                'filename': path_obj.name,
                'path': str(path_obj),
                'pid': str(pid),
                'camid': camid,
                'identity_pred': f'player_{pid}'
            }
            gallery_meta.append(meta)
            gallery_map[path_obj.name] = str(path_obj)

    STATE['ready'] = True
    STATE['device'] = str(device)
    STATE['model'] = model
    STATE['transform'] = transform
    STATE['gallery_feats'] = torch.cat(gallery_feats, dim=0)
    STATE['gallery_meta'] = gallery_meta
    STATE['gallery_map'] = gallery_map
    STATE['cfg'] = config


@app.on_event('startup')
def startup_event():
    build_gallery_cache()


# ===== 4. 静态资源 =====
@app.get('/static/query/{filename}')
def get_query_image(filename: str):
    file_path = (UPLOAD_DIR / filename).resolve()
    if not file_path.exists():
        raise HTTPException(status_code=404, detail='query image not found')
    return FileResponse(file_path)


@app.get('/static/gallery/{filename}')
def get_gallery_image(filename: str):
    gallery_path = STATE['gallery_map'].get(filename)
    if not gallery_path:
        raise HTTPException(status_code=404, detail='gallery image not found')
    return FileResponse(gallery_path)


# ===== 5. API =====
@app.get('/api/health')
def health():
    if not STATE['ready']:
        return {
            'success': False,
            'service': 'basketball-reid-demo',
            'status': 'loading'
        }

    config = STATE['cfg']
    return {
        'success': True,
        'service': 'basketball-reid-demo',
        'status': 'running',
        'device': STATE['device'],
        'model_name': 'BallCarrier ReID',
        'model_version': 'visual-v1.0.0',
        'backbone': 'TransReID + CDA + TokenFilter',
        'feature_dim': 768,
        'gallery_size': len(STATE['gallery_meta']),
        'config_file': str(CONFIG_FILE),
        'weight_file': str(WEIGHT_FILE),
        'input_size': list(config.INPUT.SIZE_TEST)
    }


@app.post('/api/reid/infer')
async def infer(
    file: UploadFile = File(...),
    topk: int = Form(3),
    show_process: bool = Form(True)
):
    if not STATE['ready']:
        raise HTTPException(status_code=503, detail='model service is not ready')

    suffix = Path(file.filename or 'query.jpg').suffix.lower() or '.jpg'
    if suffix not in {'.jpg', '.jpeg', '.png', '.webp'}:
        raise HTTPException(status_code=400, detail='unsupported file type')

    content = await file.read()
    save_name = f'query_{uuid.uuid4().hex[:12]}{suffix}'
    save_path = UPLOAD_DIR / save_name
    save_path.write_bytes(content)

    total_start = time.time()

    preprocess_start = time.time()
    image = Image.open(save_path).convert('RGB')
    transform = STATE['transform']
    img_tensor = transform(image).unsqueeze(0)
    camid = parse_camid(file.filename or save_name)
    viewid = 1
    preprocess_ms = (time.time() - preprocess_start) * 1000

    feature_start = time.time()
    q_feat = extract_feature(
        STATE['model'],
        img_tensor,
        torch.tensor([camid], dtype=torch.int64),
        torch.tensor([viewid], dtype=torch.int64),
        torch.device(STATE['device'])
    )
    feature_ms = (time.time() - feature_start) * 1000

    retrieval_start = time.time()
    gallery_feats = STATE['gallery_feats'].to(q_feat.device)
    similarities = torch.mm(q_feat, gallery_feats.t()).squeeze(0)
    k = min(max(int(topk), 1), len(STATE['gallery_meta']))
    values, indices = torch.topk(similarities, k=k, largest=True)
    retrieval_ms = (time.time() - retrieval_start) * 1000

    results = []
    for rank, (score, index) in enumerate(zip(values.tolist(), indices.tolist()), start=1):
        meta = STATE['gallery_meta'][index]
        results.append({
            'rank': rank,
            'image_id': meta['image_id'],
            'image_url': f"/static/gallery/{meta['filename']}",
            'similarity': round(float(score), 4),
            'identity_pred': meta['identity_pred']
        })

    total_ms = (time.time() - total_start) * 1000

    return {
        'success': True,
        'message': 'inference success',
        'data': {
            'query_image_url': f'/static/query/{save_name}',
            'query_id': Path(file.filename or save_name).stem,
            'model_name': 'BallCarrier ReID',
            'model_version': 'visual-v1.0.0',
            'backbone': 'TransReID + CDA + TokenFilter',
            'device': STATE['device'],
            'feature_dim': 768,
            'gallery_size': len(STATE['gallery_meta']),
            'topk': k,
            'results': results,
            'timings': {
                'preprocess_ms': round(preprocess_ms, 2),
                'feature_extract_ms': round(feature_ms, 2),
                'retrieval_ms': round(retrieval_ms, 2),
                'total_ms': round(total_ms, 2)
            },
            'pipeline_status': [
                {'name': '接收 Query 图片', 'status': 'done'},
                {'name': '图像预处理', 'status': 'done'},
                {'name': '特征提取', 'status': 'done'},
                {'name': 'Gallery 检索匹配', 'status': 'done'},
                {'name': 'Top-K 结果生成', 'status': 'done'}
            ] if show_process else []
        }
    }
