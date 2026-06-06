<template>
  <div class="glass-panel light-panel metrics-panel">
    <div class="section-title-row compact">
      <div>
        <p class="eyebrow">Metrics</p>
        <h3>指标面板</h3>
      </div>
      <el-tag effect="plain" class="metric-tag">Inference Insight</el-tag>
    </div>

    <div v-if="loading" class="metrics-grid">
      <el-skeleton v-for="n in 8" :key="n" animated class="metric-skeleton">
        <template #template>
          <div class="metric-card skeleton-card">
            <el-skeleton-item variant="text" style="width: 45%" />
            <el-skeleton-item variant="h3" style="width: 70%; margin-top: 10px" />
            <el-skeleton-item variant="text" style="width: 55%; margin-top: 10px" />
          </div>
        </template>
      </el-skeleton>
    </div>

    <div v-else class="metrics-grid">
      <div v-for="metric in metrics" :key="metric.label" class="metric-card">
        <span>{{ metric.label }}</span>
        <strong>{{ metric.value }}</strong>
        <small>{{ metric.sub }}</small>
      </div>
    </div>
  </div>
</template>

<script setup>
defineProps({
  metrics: {
    type: Array,
    default: () => []
  },
  loading: {
    type: Boolean,
    default: false
  }
})
</script>
