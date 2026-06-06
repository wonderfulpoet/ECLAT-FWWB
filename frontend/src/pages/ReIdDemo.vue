<template>
  <div class="page-shell warm-shell">
    <div class="page-bg page-bg-grid warm-grid"></div>
    <div class="page-bg page-bg-glow warm-glow"></div>

    <main class="page-content">
      <TopNav />
      <HeroBanner />

      <section class="main-workspace">
        <div class="left-panel-wrap">
          <UploadPanel
            :query-preview="queryPreview"
            :loading="loading"
            :settings="settings"
            :model-meta="modelMeta"
            @file-selected="handleFileSelected"
            @use-demo="runDemo"
            @clear="clearAll"
            @start="startInference"
            @update:settings="updateSettings"
          />
        </div>

        <div class="right-panel-wrap" ref="resultRef">
          <PipelineStepper v-if="settings.showProcess" :steps="pipelineSteps" :running="loading" />

          <div class="glass-panel light-panel results-panel">
            <div class="section-title-row compact">
              <div>
                <p class="eyebrow">Search Results</p>
                <h3>Top {{ settings.topk }} 检索结果</h3>
              </div>
              <el-tag effect="plain" class="overview-tag">Top 1 强高亮</el-tag>
            </div>

            <div v-if="!hasResponse && !loading" class="empty-state">
              <div class="empty-illustration warm-empty"></div>
              <h4>等待 Query 图片</h4>
              <p>上传一张篮球持球人图像，或点击“示例演示”查看完整可视化流程。</p>
            </div>

            <div v-else-if="hasResponse && result.results.length === 0" class="empty-state small">
              <div class="empty-illustration low-opacity warm-empty"></div>
              <h4>无返回结果</h4>
              <p>当前未检索到有效候选，请重试或更换 Query 图像。</p>
            </div>

            <div v-else class="result-grid">
              <ResultCard
                v-for="item in result.results"
                :key="item.rank"
                :item="item"
              />
            </div>
          </div>

          <MetricsPanel :loading="loading" :metrics="metricsList" />

          <div class="chart-grid" v-if="hasResult">
            <SimilarityChart v-if="settings.showSimilarityChart" :results="result.results" />
            <TimeCostChart :timings="result.timings" />
          </div>
        </div>
      </section>

      <ProjectHighlights />
      <ProjectSummaryCollapse :sections="projectSummarySections" />
    </main>
  </div>
</template>

<script setup>
import { computed, nextTick, onBeforeUnmount, onMounted, ref } from 'vue'
import { ElMessage } from 'element-plus'
import TopNav from '../components/TopNav.vue'
import HeroBanner from '../components/HeroBanner.vue'
import UploadPanel from '../components/UploadPanel.vue'
import PipelineStepper from '../components/PipelineStepper.vue'
import ResultCard from '../components/ResultCard.vue'
import MetricsPanel from '../components/MetricsPanel.vue'
import SimilarityChart from '../components/SimilarityChart.vue'
import TimeCostChart from '../components/TimeCostChart.vue'
import ProjectHighlights from '../components/ProjectHighlights.vue'
import ProjectSummaryCollapse from '../components/ProjectSummaryCollapse.vue'
import { healthCheck, inferReid } from '../api/reid'
import {
  defaultModelMeta,
  pipelineTemplate,
  projectSummarySections
} from '../mock/reidMock'

const loading = ref(false)
const queryFile = ref(null)
const queryPreview = ref('')
const resultRef = ref(null)
const healthStatus = ref({ success: false, status: 'unknown' })
const result = ref(null)
const pipelineSteps = ref(structuredClone(pipelineTemplate))
const modelMeta = ref({ ...defaultModelMeta })
const settings = ref({
  topk: 3,
  showProcess: true,
  showSimilarityChart: true
})

let stepTimer = null

const hasResponse = computed(() => !!result.value)
const hasResult = computed(() => Array.isArray(result.value?.results) && result.value.results.length > 0)

const metricsList = computed(() => {
  const data = result.value || {}
  const timings = data.timings || {}
  const top1 = data.results?.[0]?.similarity ? `${(data.results[0].similarity * 100).toFixed(2)}%` : '--'

  return [
    { label: '预处理耗时', value: formatMs(timings.preprocess_ms), sub: 'Image Normalize' },
    { label: '特征提取耗时', value: formatMs(timings.feature_extract_ms), sub: 'Backbone Forward' },
    { label: '检索匹配耗时', value: formatMs(timings.retrieval_ms), sub: 'Gallery Search' },
    { label: '总推理耗时', value: formatMs(timings.total_ms), sub: 'Total Pipeline' },
    { label: '返回候选数', value: data.results?.length ?? 0, sub: `Top ${data.topk ?? settings.value.topk}` },
    { label: '当前 Top 1 相似度', value: top1, sub: 'Highest Match' },
    { label: '设备信息', value: data.device || '--', sub: 'Inference Device' },
    { label: 'Query ID', value: data.query_id || '--', sub: 'Request Trace' },
    { label: 'Feature Dim', value: data.feature_dim || '--', sub: 'Embedding Space' },
    { label: 'Gallery Size', value: data.gallery_size || '--', sub: 'Search Pool' },
    { label: 'Model Version', value: data.model_version || '--', sub: 'Release Tag' },
    { label: 'Backbone', value: data.backbone || '--', sub: data.model_name || 'Model Info' }
  ]
})

onMounted(async () => {
  healthStatus.value = await healthCheck()
  if (healthStatus.value.success && healthStatus.value.device) {
    modelMeta.value = {
      ...modelMeta.value,
      device: healthStatus.value.device,
      gallery_size: healthStatus.value.gallery_size || modelMeta.value.gallery_size,
      model_name: healthStatus.value.model_name || modelMeta.value.model_name,
      backbone: healthStatus.value.backbone || modelMeta.value.backbone,
      feature_dim: healthStatus.value.feature_dim || modelMeta.value.feature_dim,
      model_version: healthStatus.value.model_version || modelMeta.value.model_version
    }
  }
})

onBeforeUnmount(() => {
  clearStepTimer()
  if (queryPreview.value?.startsWith('blob:')) {
    URL.revokeObjectURL(queryPreview.value)
  }
})

function clearStepTimer() {
  if (stepTimer) {
    clearInterval(stepTimer)
    stepTimer = null
  }
}

function formatMs(value) {
  return typeof value === 'number' ? `${value.toFixed(1)} ms` : '--'
}

function updateSettings(nextSettings) {
  settings.value = nextSettings
}

function handleFileSelected(file) {
  queryFile.value = file
  if (queryPreview.value?.startsWith('blob:')) {
    URL.revokeObjectURL(queryPreview.value)
  }
  queryPreview.value = URL.createObjectURL(file)
}

function clearAll() {
  queryFile.value = null
  if (queryPreview.value?.startsWith('blob:')) {
    URL.revokeObjectURL(queryPreview.value)
  }
  queryPreview.value = ''
  loading.value = false
  result.value = null
  pipelineSteps.value = structuredClone(pipelineTemplate)
  clearStepTimer()
}

function simulatePipeline() {
  clearStepTimer()
  pipelineSteps.value = structuredClone(pipelineTemplate)
  let current = 0

  stepTimer = setInterval(() => {
    pipelineSteps.value = pipelineSteps.value.map((item, index) => {
      if (index < current) return { ...item, status: 'done' }
      if (index === current) return { ...item, status: 'process' }
      return { ...item, status: 'wait' }
    })
    current += 1

    if (current > pipelineSteps.value.length) {
      clearStepTimer()
    }
  }, 450)
}

function applyResult(payload, fromDemo = false) {
  result.value = payload
  modelMeta.value = {
    model_name: payload.model_name,
    backbone: payload.backbone,
    device: payload.device,
    feature_dim: payload.feature_dim,
    gallery_size: payload.gallery_size,
    model_version: payload.model_version
  }

  if (fromDemo && !queryPreview.value) {
    queryPreview.value = payload.query_image_url
  }

  pipelineSteps.value = payload.pipeline_status?.length
    ? payload.pipeline_status
    : pipelineSteps.value.map((item) => ({ ...item, status: 'done' }))
}

async function scrollToResults() {
  await nextTick()
  resultRef.value?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

async function startInference() {
  if (!queryFile.value) {
    ElMessage.warning('请先上传 Query 图片')
    return
  }

  loading.value = true
  simulatePipeline()

  try {
    const response = await inferReid({
      file: queryFile.value,
      topk: settings.value.topk,
      showProcess: settings.value.showProcess
    })

    if (!response?.success) {
      throw new Error(response?.message || 'inference failed')
    }

    applyResult(response.data)
    await scrollToResults()
  } catch (error) {
    pipelineSteps.value = structuredClone(pipelineTemplate)
  } finally {
    loading.value = false
    clearStepTimer()
  }
}

async function runDemo() {
  loading.value = true
  simulatePipeline()

  try {
    const response = await inferReid({
      topk: settings.value.topk,
      showProcess: settings.value.showProcess,
      mock: true
    })
    applyResult(response.data, true)
    await scrollToResults()
  } finally {
    loading.value = false
    clearStepTimer()
  }
}
</script>
