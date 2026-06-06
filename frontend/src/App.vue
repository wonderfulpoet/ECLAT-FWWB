<template>
  <SplashEnvelope v-if="showSplash" @finished="showSplash = false" />
  <router-view v-else />
</template>

<script setup>
import { ref } from 'vue'
import SplashEnvelope from './components/SplashEnvelope.vue'

const showSplash = ref(true)
</script>
