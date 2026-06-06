<template>
  <section class="summary-section glass-panel light-panel">
    <div class="section-title-row">
      <div>
        <p class="eyebrow">Project Summary</p>
        <h2>项目概览</h2>
      </div>
      <el-tag effect="plain" class="overview-tag">Code Summary</el-tag>
    </div>

    <el-collapse v-model="activeName" accordion class="summary-collapse">
      <el-collapse-item
        v-for="section in sections"
        :key="section.key"
        :name="section.key"
      >
        <template #title>
          <div class="collapse-title">
            <el-icon><component :is="section.icon" /></el-icon>
            <span>{{ section.title }}</span>
          </div>
        </template>

        <div class="summary-item-list">
          <div v-for="(item, idx) in section.items" :key="idx" class="summary-item">
            {{ item }}
          </div>
        </div>
      </el-collapse-item>
    </el-collapse>
  </section>
</template>

<script setup>
import { ref } from 'vue'

defineProps({
  sections: {
    type: Array,
    default: () => []
  }
})

const activeName = ref('architecture')
</script>
