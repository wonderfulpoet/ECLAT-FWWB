<template>
  <div class="page-shell warm-shell">
    <div class="page-bg page-bg-grid warm-grid"></div>
    <div class="page-bg page-bg-glow warm-glow"></div>

    <main class="page-content">
      <TopNav />

      <section class="home-cover glass-panel light-panel home-cover-panel">
        <div class="home-cover-copy">
          <p class="cover-kicker"></p>
          <h1>基于复杂运动场景的篮球<br />持球人身份重识别系统</h1>
          <p class="cover-desc">
            聚焦真实比赛视频中的持球球员身份识别，<br>服务于个人高光生成、赛事分析与篮球智能内容生产。
          </p>
          <div class="cover-actions">
            <el-button type="warning" size="large" round @click="goDemo">开始尝试</el-button>
            <el-button plain size="large" round @click="scrollToIntro">项目概要介绍</el-button>
          </div>
        </div>

        <div class="home-cover-visual">
          <div class="warm-radar home-radar">
            <div class="court-line line-main"></div>
            <div class="court-line line-arc"></div>
            <div class="radar-ring ring-1"></div>
            <div class="radar-ring ring-2"></div>
            <div class="radar-ring ring-3"></div>
            <div class="radar-scan"></div>
            <div class="radar-ball"></div>
            <div class="player-card player-a warm-card">
              <span>Query</span>
              <strong>Ball Handler</strong>
            </div>
            <div class="player-card player-b warm-card">
              <span>Gallery</span>
              <strong>Top Match</strong>
            </div>
          </div>
        </div>
      </section>

      <section class="overview-metrics" ref="introRef">
        <div class="metric-pill glass-panel light-panel" v-for="item in metricPills" :key="item.label">
          <span>{{ item.label }}</span>
          <strong>{{ item.value }}</strong>
        </div>
      </section>

      <section class="intro-section">
        <div class="section-title-row">
          <div>
            <p class="eyebrow">Project Background</p>
            <h2>项目背景与创意描述</h2>
          </div>
          <el-tag effect="plain" class="overview-tag"></el-tag>
        </div>

        <div class="intro-grid intro-grid-home">
          <div class="intro-card glass-panel light-panel">
            <h3>前言</h3>
            <p>
              体育短视频与智能赛事分析快速发展，围绕篮球场景的自动化内容生产已成为智慧体育的重要方向。
              项目聚焦真实比赛视频中的持球球员身份识别，面向复杂运动场景提供稳定、自动化的细粒度重识别能力。
            </p>
          </div>
          <div class="intro-card glass-panel light-panel">
            <h3>创意描述</h3>
            <p>
              方案以 ViT 重识别框架为基础，围绕前景聚焦、细节保持与局部判别三条主线统一建模，使模型在跨时刻、跨姿态、跨场景检索时持续关注号码边缘、鞋履、体态与局部纹理等稳定身份线索。
            </p>
          </div>
          <div class="intro-card glass-panel light-panel">
            <h3>目标对象</h3>
            <p>
              系统可面向球秀科技、智慧篮球场馆、校园赛事平台和体育短视频团队，服务持球人识别、图像检索、多镜头关联分析与个性化集锦生成。
            </p>
          </div>
        </div>
      </section>

      <section class="feature-section">
        <div class="section-title-row">
          <div>
            <p class="eyebrow">Functional Modules</p>
            <h2>核心功能链路</h2>
          </div>
          <el-tag effect="plain" class="overview-tag"></el-tag>
        </div>

        <div class="feature-grid">
          <div v-for="item in featureCards" :key="item.title" class="feature-card glass-panel light-panel">
            <div class="feature-index">{{ item.index }}</div>
            <h3>{{ item.title }}</h3>
            <p>{{ item.desc }}</p>
          </div>
        </div>
      </section>

      <section class="feature-section">
        <div class="section-title-row">
          <div>
            <p class="eyebrow">Deployment & Audience</p>
            <h2>应用环境与落地方向</h2>
          </div>
          <el-tag effect="plain" class="overview-tag"></el-tag>
        </div>

        <div class="deployment-grid">
          <div class="deployment-card glass-panel light-panel">
            <h3>运行环境</h3>
            <ul>
              <li>Ubuntu 22.04 + PyTorch 2.10.0+cu128 + CUDA 12.8</li>
              <li>输入尺寸统一为 256 × 128，训练优化器为 SGD</li>
              <li>支持网页端接口接入，适配 Windows 与 Linux 服务器部署</li>
            </ul>
          </div>
          <div class="deployment-card glass-panel light-panel">
            <h3>应用价值</h3>
            <ul>
              <li>服务个人高光生成与 AI 体育内容生产</li>
              <li>提升赛事分析自动化水平与内容生成效率</li>
              <li>后续可扩展至小程序、App 与更多篮球智能终端</li>
            </ul>
          </div>
        </div>
      </section>

      <section class="cta-section glass-panel light-panel">
        <div>
          <p class="eyebrow">Ready for Demo</p>
          <h2>进入推理可视化页面</h2>
          <p>上传一张 query 图像，即可调用远程服务器返回 Top-3 检索结果、流程状态和耗时指标。</p>
        </div>
        <el-button type="warning" size="large" round @click="goDemo">开始尝试</el-button>
      </section>
    </main>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import TopNav from '../components/TopNav.vue'

const router = useRouter()
const introRef = ref(null)

const metricPills = [
  { label: '赛题', value: '【A11】' },
  { label: '平均指标', value: 'mAP 92.2%' },
  { label: '首位命中', value: 'Rank-1 94.5%' },
  { label: '单次匹配', value: '14.75 ms' }
]

const featureCards = [
  {
    index: '01',
    title: '特征提取模块',
    desc: '以 ViT Base 为主干，结合局部分支机制联合建模球员全局轮廓与局部判别信息。'
  },
  {
    index: '02',
    title: '前景强化与抗遮挡模块',
    desc: '通过高频特征注入保留运动模糊下易丢失的纹理细节，并借助前景 token 筛选抑制背景与遮挡干扰。'
  },
  {
    index: '03',
    title: '检索匹配与排序模块',
    desc: '对 Query 与 Gallery 特征进行相似度计算与高效检索，支撑高精度、低时延的在线查询服务。'
  },
  {
    index: '04',
    title: '特色综述',
    desc: '整体方案兼顾精度与效率，强化同队球衣区分、复杂背景聚焦能力与工程部署可行性。'
  }
]

function goDemo() {
  router.push('/demo')
}

function scrollToIntro() {
  introRef.value?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}
</script>
