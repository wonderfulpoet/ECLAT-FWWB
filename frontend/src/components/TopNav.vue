<template>
  <header class="top-nav glass-panel light-panel">
    <div class="brand-block" @click="goHome">
      <div class="brand-mark">BC</div>
      <div>
        <strong>BallCarrier ReID</strong>
        <span>篮球持球人身份重识别系统</span>
      </div>
    </div>

    <div class="nav-actions">
      <el-button text class="nav-link" @click="goHome">项目概览</el-button>
      <el-button type="warning" round class="nav-primary" @click="goDemo">开始尝试</el-button>
    </div>
  </header>
</template>

<script setup>
import { useRouter } from 'vue-router'

const router = useRouter()

function goHome() {
  router.push('/')
}

function goDemo() {
  router.push('/demo')
}
</script>
