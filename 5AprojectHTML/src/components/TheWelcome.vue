<script setup lang="ts">
import WelcomeItem from './WelcomeItem.vue'
import DocumentationIcon from './icons/IconDocumentation.vue'
import ToolingIcon from './icons/IconTooling.vue'
import EcosystemIcon from './icons/IconEcosystem.vue'
import CommunityIcon from './icons/IconCommunity.vue'
import SupportIcon from './icons/IconSupport.vue'
</script>

<template>
  <WelcomeItem>
    <template #icon>
      <DocumentationIcon />
    </template>
    <template #heading>Documentation</template>

    README.md 提供了这个项目的基本信息
  </WelcomeItem>

  <WelcomeItem>
    <template #icon>
      <ToolingIcon />
    </template>
    <template #heading>Tooling</template>

    这个项目的前端框架基于
    <a href="https://vitejs.dev/guide/features.html" target="_blank" rel="noopener">Vite</a>. 
    <br>
    这个项目的编辑器基于
    <a href="https://code.visualstudio.com/" target="_blank" rel="noopener">VSCode</a>. 
    <br>
    这个项目的组件基于 <a href="https://element-plus.org/zh-CN/" target="_blank" rel="noopener">Element-plus</a>
  </WelcomeItem>

  <WelcomeItem>
    <template #icon>
      <EcosystemIcon />
    </template>
    <template #heading>Content introduction</template>
    利用 python 完成数据的爬取和分析，并使用 html 进行展示
  </WelcomeItem>

  <WelcomeItem>
    <template #icon>
      <CommunityIcon />
    </template>
    <template #heading>Communication</template>
    Author: 23 计算机 宿子腾
    <br>
    QQ: 2311605992
    <br>
    TEL: 18354616962
  </WelcomeItem>

  <WelcomeItem>
    <template #icon>
      <SupportIcon />
    </template>
    <template #heading>Support Me</template>

    As an independent project. You can help me by WeChat Pay.
  </WelcomeItem>
</template>
