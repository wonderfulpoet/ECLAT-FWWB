<template>
  <div class="glass-panel light-panel upload-panel">
    <div class="section-title-row">
      <div>
        <p class="eyebrow">Inference Input</p>
        <h3>输入与控制面板</h3>
      </div>
      <el-tag effect="plain" class="overview-tag">Query Upload</el-tag>
    </div>

    <el-upload
      class="upload-dropzone"
      drag
      :auto-upload="true"
      :show-file-list="false"
      accept="image/png,image/jpeg,image/jpg,image/webp"
      :before-upload="handleBeforeUpload"
    >
      <template v-if="queryPreview">
        <div class="preview-wrapper">
          <img :src="queryPreview" alt="query preview" class="query-preview-image" />
          <div class="preview-mask">点击或拖拽替换图片</div>
        </div>
      </template>
      <template v-else>
        <el-icon class="upload-icon"><UploadFilled /></el-icon>
        <div class="el-upload__text">拖拽图片到此处，或 <em>点击上传 Query</em></div>
        <div class="upload-tip">支持 JPG / PNG / WEBP；建议使用 query 文件夹中的纵向人物裁切图</div>
      </template>
    </el-upload>

    <div class="action-row">
      <el-button @click="$emit('use-demo')" class="ghost-btn">
        <el-icon><MagicStick /></el-icon>
        示例演示
      </el-button>
      <el-button @click="$emit('clear')" class="ghost-btn">
        <el-icon><Delete /></el-icon>
        清空
      </el-button>
      <el-button
        type="warning"
        class="infer-btn"
        :loading="loading"
        @click="$emit('start')"
      >
        <el-icon><Promotion /></el-icon>
        开始推理
      </el-button>
    </div>

    <div class="panel-subsection">
      <div class="section-mini-title">推理参数</div>
      <div class="control-item">
        <span>Top K</span>
        <el-slider
          :model-value="settings.topk"
          :min="1"
          :max="10"
          show-input
          size="small"
          @update:model-value="updateSetting('topk', $event)"
        />
      </div>
      <div class="switch-grid">
        <div class="switch-item">
          <div>
            <strong>显示推理过程</strong>
            <p>展示阶段状态与过程变化</p>
          </div>
          <el-switch
            :model-value="settings.showProcess"
            @update:model-value="updateSetting('showProcess', $event)"
          />
        </div>
        <div class="switch-item">
          <div>
            <strong>显示相似度柱状图</strong>
            <p>适合答辩时快速解释 Top K 置信度</p>
          </div>
          <el-switch
            :model-value="settings.showSimilarityChart"
            @update:model-value="updateSetting('showSimilarityChart', $event)"
          />
        </div>
      </div>
    </div>

    <div class="panel-subsection model-meta-box">
      <div class="section-mini-title">当前模型信息</div>
      <div class="meta-grid">
        <div class="meta-item">
          <label>Model Name</label>
          <strong>{{ modelMeta.model_name || '--' }}</strong>
        </div>
        <div class="meta-item">
          <label>Backbone</label>
          <strong>{{ modelMeta.backbone || '--' }}</strong>
        </div>
        <div class="meta-item">
          <label>Device</label>
          <strong>{{ modelMeta.device || '--' }}</strong>
        </div>
        <div class="meta-item">
          <label>Feature Dim</label>
          <strong>{{ modelMeta.feature_dim || '--' }}</strong>
        </div>
        <div class="meta-item">
          <label>Gallery Size</label>
          <strong>{{ modelMeta.gallery_size || '--' }}</strong>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ElMessage } from 'element-plus'

const props = defineProps({
  queryPreview: { type: String, default: '' },
  loading: { type: Boolean, default: false },
  settings: {
    type: Object,
    required: true
  },
  modelMeta: {
    type: Object,
    required: true
  }
})

const emit = defineEmits(['file-selected', 'use-demo', 'clear', 'start', 'update:settings'])

const allowedTypes = ['image/png', 'image/jpeg', 'image/jpg', 'image/webp']

function handleBeforeUpload(file) {
  if (!allowedTypes.includes(file.type)) {
    ElMessage.error('图片格式不合法，请上传 JPG、PNG 或 WEBP')
    return false  // 阻止不合法文件
  }
  emit('file-selected', file)
  return true // 允许合法文件上传
}

function updateSetting(key, value) {
  emit('update:settings', {
    ...props.settings,
    [key]: value
  })
}
</script>
