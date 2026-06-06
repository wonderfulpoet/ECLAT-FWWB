<template>
  <div class="splash-screen">
    <div class="splash-noise"></div>
    <div class="envelope-stage" :class="{ 'is-open': opened }">
      <div class="envelope-shadow"></div>
      <div class="envelope-body">
        <div class="envelope-back"></div>
        <div class="envelope-letter">
          <div class="letter-badge">BallCarrier ReID</div>
          <h2>基于复杂运动场景的篮球持球人身份重识别系统</h2>
          <p>     Loading...</p>
        </div>
        <div class="envelope-flap"></div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'

const emit = defineEmits(['finished'])
const opened = ref(false)

onMounted(() => {
  setTimeout(() => {
    opened.value = true
  }, 500)

  setTimeout(() => {
    emit('finished')
  }, 2600)
})
</script>
