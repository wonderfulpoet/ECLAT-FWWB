<template>
  <div class="result-card glass-panel light-panel" :class="{ champion: item.rank === 1 }">
    <div class="result-rank">
      <span>Top {{ item.rank }}</span>
      <el-tag v-if="item.rank === 1" effect="dark" class="tag-top1">Highest Match</el-tag>
      <el-tag v-else-if="item.rank === 2" effect="plain" class="tag-top2">Same Identity</el-tag>
      <el-tag v-else effect="plain" class="tag-top3">Strong Confidence</el-tag>
    </div>

    <el-image
      class="result-image"
      :src="item.image_url"
      fit="cover"
      :preview-src-list="previewList"
      preview-teleported
    >
      <template #error>
        <div class="image-fallback">No Image</div>
      </template>
    </el-image>

    <div class="result-meta">
      <div class="meta-pair">
        <label>Image ID</label>
        <strong>{{ item.image_id }}</strong>
      </div>
      <div class="meta-pair">
        <label>Identity Pred</label>
        <strong>{{ item.identity_pred }}</strong>
      </div>
    </div>

    <div class="similarity-box">
      <div class="sim-header">
        <span>Similarity</span>
        <strong>{{ similarityPercent }}%</strong>
      </div>
      <el-progress
        :percentage="Number(similarityPercent)"
        :stroke-width="10"
        :show-text="false"
      />
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  item: {
    type: Object,
    required: true
  }
})

const similarityPercent = computed(() => (props.item.similarity * 100).toFixed(2))
const previewList = computed(() => [props.item.image_url])
</script>
