import axios from 'axios'
import { ElMessage } from 'element-plus'
import { healthMock, reidMockResponse, wait } from '../mock/reidMock'

const rawApiBase = import.meta.env.VITE_API_BASE_URL || '/'
const rawAssetBase = import.meta.env.VITE_ASSET_BASE_URL || rawApiBase

const API_BASE_URL = rawApiBase.endsWith('/') && rawApiBase.length > 1 ? rawApiBase.slice(0, -1) : rawApiBase
const ASSET_BASE_URL = rawAssetBase.endsWith('/') && rawAssetBase.length > 1 ? rawAssetBase.slice(0, -1) : rawAssetBase

const service = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000
})

service.interceptors.response.use(
  (response) => response.data,
  (error) => {
    if (error.code === 'ECONNABORTED') {
      ElMessage.error('模型推理超时，请重试')
    } else {
      ElMessage.error(error?.response?.data?.message || '接口调用失败，请检查后端服务')
    }
    return Promise.reject(error)
  }
)

export function resolveAssetUrl(url) {
  if (!url) return ''
  if (/^(https?:)?\/\//.test(url) || url.startsWith('blob:') || url.startsWith('data:')) {
    return url
  }
  if (!ASSET_BASE_URL || ASSET_BASE_URL === '/') {
    return url
  }
  return `${ASSET_BASE_URL}${url.startsWith('/') ? '' : '/'}${url}`
}

function normalizeInferPayload(payload) {
  const data = payload?.data || {}
  return {
    ...payload,
    data: {
      ...data,
      query_image_url: resolveAssetUrl(data.query_image_url),
      results: (data.results || []).map((item) => ({
        ...item,
        image_url: resolveAssetUrl(item.image_url)
      }))
    }
  }
}

export async function healthCheck({ mock = false } = {}) {
  if (mock) {
    await wait(350)
    return healthMock
  }

  try {
    return await service.get('/api/health')
  } catch (error) {
    return {
      success: false,
      service: 'basketball-reid-demo',
      status: 'offline'
    }
  }
}

export async function inferReid({ file, topk = 3, showProcess = true, mock = false } = {}) {
  if (mock) {
    await wait(1200)
    return normalizeInferPayload({
      ...reidMockResponse,
      data: {
        ...reidMockResponse.data,
        topk,
        results: reidMockResponse.data.results.slice(0, topk)
      }
    })
  }

  const formData = new FormData()
  formData.append('file', file)
  formData.append('topk', String(topk))
  formData.append('show_process', String(showProcess))

  const response = await service.post('/api/reid/infer', formData, {
    headers: {
      'Content-Type': 'multipart/form-data'
    }
  })

  return normalizeInferPayload(response)
}
