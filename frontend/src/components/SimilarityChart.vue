<template>
  <div class="glass-panel light-panel chart-panel">
    <div class="section-title-row compact">
      <div>
        <p class="eyebrow">Visual Analytics</p>
        <h3>Top K 相似度柱状图</h3>
      </div>
      <el-tag effect="plain" class="overview-tag">ECharts</el-tag>
    </div>
    <v-chart class="chart-box" :option="option" autoresize />
  </div>
</template>

<script setup>
import { computed } from 'vue'
import VChart from 'vue-echarts'

const props = defineProps({
  results: {
    type: Array,
    default: () => []
  }
})

const option = computed(() => ({
  backgroundColor: 'transparent',
  tooltip: {
    trigger: 'axis'
  },
  grid: {
    left: 20,
    right: 20,
    bottom: 10,
    top: 36,
    containLabel: true
  },
  xAxis: {
    type: 'category',
    data: props.results.map((item) => `Top-${item.rank}`),
    axisLabel: { color: '#8b5b2a' },
    axisLine: { lineStyle: { color: 'rgba(180, 104, 24, 0.25)' } }
  },
  yAxis: {
    type: 'value',
    min: 0,
    max: 100,
    axisLabel: { color: '#9a6b3f', formatter: '{value}%' },
    splitLine: { lineStyle: { color: 'rgba(220, 173, 120, 0.18)' } }
  },
  series: [
    {
      type: 'bar',
      barWidth: 28,
      data: props.results.map((item) => Number((item.similarity * 100).toFixed(2))),
      itemStyle: {
        borderRadius: [10, 10, 0, 0],
        color: {
          type: 'linear',
          x: 0,
          y: 0,
          x2: 0,
          y2: 1,
          colorStops: [
            { offset: 0, color: '#ffb45a' },
            { offset: 0.55, color: '#ff8a1f' },
            { offset: 1, color: '#f06a00' }
          ]
        }
      },
      emphasis: {
        scale: true
      },
      animationDuration: 900
    }
  ]
}))
</script>
