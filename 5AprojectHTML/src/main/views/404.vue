<script setup>

import { onMounted, ref } from "vue";
import { ElMessage } from 'element-plus'

const currentTime = ref(new Date().toLocaleString());
onMounted(() => {
    setInterval(() => {
        currentTime.value = new Date().toLocaleString();
    }, 1000);
});



</script>

<template>
    <div style="display: flex; flex-direction: column">
        <el-empty description="当前目录未找到"/>
    </div>
</template>
  