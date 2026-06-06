<template>
  <div class="glass-panel light-panel chart-panel">
    <div class="section-title-row compact">
      <div>
        <p class="eyebrow">Latency Breakdown</p>
        <h3>阶段耗时占比</h3>
      </div>
      <el-tag effect="plain" class="overview-tag">Runtime</el-tag>
    </div>
    <v-chart class="chart-box" :option="option" autoresize />
  </div>
</template>

<script setup>
import { computed } from 'vue'
import VChart from 'vue-echarts'

const props = defineProps({
  timings: {
    type: Object,
    default: () => ({})
  }
})

const option = computed(() => {
  const source = [
    { name: '预处理', value: Number(props.timings.preprocess_ms || 0) },
    { name: '特征提取', value: Number(props.timings.feature_extract_ms || 0) },
    { name: '检索匹配', value: Number(props.timings.retrieval_ms || 0) }
  ]

  return {
    backgroundColor: 'transparent',
    tooltip: {
      trigger: 'item',
      formatter: '{b}: {c} ms ({d}%)'
    },
    legend: {
      bottom: 0,
      textStyle: { color: '#8b5b2a' }
    },
    series: [
      {
        type: 'pie',
        radius: ['46%', '72%'],
        center: ['50%', '46%'],
        data: source,
        label: {
          color: '#6f4518',
          formatter: '{b}\n{d}%'
        },
        itemStyle: {
          borderColor: '#fff7ef',
          borderWidth: 4,
          color: (params) => ['#ffb254', '#ff8a1f', '#f06100'][params.dataIndex]
        },
        animationDuration: 900
      }
    ],
    graphic: [
      {
        type: 'text',
        left: 'center',
        top: '39%',
        style: {
          text: `${Number(props.timings.total_ms || 0).toFixed(1)} ms`,
          fill: '#7d4311',
          fontSize: 22,
          fontWeight: 700
        }
      },
      {
        type: 'text',
        left: 'center',
        top: '49%',
        style: {
          text: 'Total',
          fill: '#9a6b3f',
          fontSize: 12
        }
      }
    ]
  }
})
</script>
