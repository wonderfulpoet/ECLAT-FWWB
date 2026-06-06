<template>
  <div class="glass-panel light-panel pipeline-panel">
    <div class="section-title-row compact">
      <div>
        <p class="eyebrow">Pipeline Status</p>
        <h3>推理流程状态</h3>
      </div>
      <el-tag :effect="running ? 'dark' : 'plain'" :class="running ? 'status-running' : 'status-ready'">
        {{ running ? '推理进行中' : '流程就绪' }}
      </el-tag>
    </div>

    <div class="pipeline-grid">
      <div
        v-for="(item, index) in steps"
        :key="item.name"
        class="pipeline-step"
        :class="[`status-${item.status}`, { pulse: item.status === 'process' }]"
      >
        <div class="step-index">{{ index + 1 }}</div>
        <div class="step-content">
          <strong>{{ item.name }}</strong>
          <span>{{ statusText[item.status] || '等待中' }}</span>
        </div>
        <div class="step-icon">
          <el-icon v-if="item.status === 'done'"><CircleCheckFilled /></el-icon>
          <el-icon v-else-if="item.status === 'process'"><Loading /></el-icon>
          <el-icon v-else><Timer /></el-icon>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
const statusText = {
  wait: '等待中',
  process: '进行中',
  done: '已完成'
}

defineProps({
  steps: {
    type: Array,
    default: () => []
  },
  running: {
    type: Boolean,
    default: false
  }
})
</script>
