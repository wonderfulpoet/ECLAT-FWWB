export const pipelineTemplate = [
  { name: '接收 Query 图片', status: 'wait' },
  { name: '图像预处理', status: 'wait' },
  { name: '特征提取', status: 'wait' },
  { name: 'Gallery 检索匹配', status: 'wait' },
  { name: 'Top-K 结果生成', status: 'wait' }
]

export const healthMock = {
  success: true,
  service: 'basketball-reid-demo',
  status: 'running',
  mode: 'mock'
}

export const reidMockResponse = {
  success: true,
  message: 'inference success',
  data: {
    query_image_url: '/mock/query-demo.svg',
    query_id: 'query_001',
    model_name: 'BallCarrier ReID',
    model_version: 'visual-v1.0.0',
    backbone: 'TransReID + CDA + TokenFilter',
    device: 'Mock Demo / Local',
    feature_dim: 768,
    gallery_size: 12840,
    topk: 3,
    results: [
      {
        rank: 1,
        image_id: 'gallery_10231',
        image_url: '/mock/gallery-top1.svg',
        similarity: 0.9621,
        identity_pred: 'player_red_11'
      },
      {
        rank: 2,
        image_id: 'gallery_08774',
        image_url: '/mock/gallery-top2.svg',
        similarity: 0.9318,
        identity_pred: 'player_red_11'
      },
      {
        rank: 3,
        image_id: 'gallery_05421',
        image_url: '/mock/gallery-top3.svg',
        similarity: 0.9172,
        identity_pred: 'player_red_11'
      }
    ],
    timings: {
      preprocess_ms: 6.8,
      feature_extract_ms: 24.7,
      retrieval_ms: 12.4,
      total_ms: 43.9
    },
    pipeline_status: [
      { name: '接收 Query 图片', status: 'done' },
      { name: '图像预处理', status: 'done' },
      { name: '特征提取', status: 'done' },
      { name: 'Gallery 检索匹配', status: 'done' },
      { name: 'Top-K 结果生成', status: 'done' }
    ]
  }
}

export const projectSummarySections = [
  {
    key: 'architecture',
    title: '模型结构与主干配置',
    icon: 'Cpu',
    items: [
      '主干结构沿用 TransReID 测试入口，加载 BallShow 数据、模型权重并执行 do_inference。',
      '测试阶段输入尺寸保持 256 × 128，Backbone 配置为 vit_base_patch16_224_TransReID，Feature Dim 为 768。',
      '当前演示页显示的 Model Name、Backbone、Device、Feature Dim 与 Gallery Size 都可直接由后端返回。'
    ]
  },
  {
    key: 'foreground',
    title: '前景增强与抗遮挡设计',
    icon: 'MagicStick',
    items: [
      '代码中新增 CDAModule，对全局 token 进行局部混合、偏移采样与交叉注意力增强。',
      'TokenFilter 会优先保留高响应前景 token，削弱背景和遮挡区域对特征提取的干扰。',
      '该设计对应项目概要中的前景聚焦、细节保持和复杂比赛遮挡鲁棒性。'
    ]
  },
  {
    key: 'retrieval',
    title: '检索流程与单次 Query 匹配',
    icon: 'DataAnalysis',
    items: [
      'BallShow 数据组织包含 query 与 bounding_box_test，两者天然对应前端的 Query 上传与 Gallery 检索展示。',
      '评估逻辑会先提取 Query 和 Gallery 特征，再进行距离计算与排序。',
      '可视化版本额外记录了单次 Query 对整库 Gallery 的匹配时间，适合直接封装为接口。'
    ]
  },
  {
    key: 'training',
    title: '训练与部署配置摘要',
    icon: 'Histogram',
    items: [
      '训练配置为 softmax_triplet 采样，NUM_INSTANCE = 4，Batch Size = 64，优化器为 SGD，训练轮数 120。',
      '项目概要说明系统运行于 Ubuntu 22.04，采用 PyTorch 2.10.0+cu128 与 CUDA 12.8。',
      '项目概览首页将这些背景信息整理为答辩型内容，推理页保持原有上传、步骤、指标和图表功能。'
    ]
  }
]

export const defaultModelMeta = {
  model_name: 'BallCarrier ReID',
  backbone: 'TransReID + CDA + TokenFilter',
  device: 'Waiting for service',
  feature_dim: 768,
  gallery_size: 12840,
  model_version: 'visual-v1.0.0'
}

export function wait(ms = 800) {
  return new Promise((resolve) => setTimeout(resolve, ms))
}
