<template>
  <section class="highlights-section">
    <div class="section-title-row">
      <div>
        <!-- <p class="eyebrow">Model Highlights</p> -->
        <!-- <h2>模型亮点</h2> -->
      </div>
      <!-- <el-tag effect="plain" class="overview-tag">Basketball ReID</el-tag> -->
    </div>

    <div class="highlight-grid">
      <div v-for="item in highlightItems" :key="item.title" class="highlight-card glass-panel light-panel">
        <div class="highlight-icon">{{ item.icon }}</div>
        <strong>{{ item.title }}</strong>
        <p>{{ item.desc }}</p>
      </div>
    </div>
  </section>
</template>

<script setup>
const highlightItems = [

]
</script>
