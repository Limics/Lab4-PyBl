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
    <div style="display: flex; flex-direction: column; justify-content: center; align-items: center; height: 80vh;">
        <el-text style="font-size: 72px; margin-bottom: 20px">
            欢迎
        </el-text>
        <el-text style="font-size: 36px; margin-bottom: 100px">
            当前时间：{{ currentTime }}
        </el-text>
        <div style="display: flex; align-items: center;">
            <el-icon><ArrowLeftBold /></el-icon>
            <el-text style="font-size: 24px; margin-left: 10px;">
                展开左侧侧边栏以查看更多功能
            </el-text>
        </div>
    </div>
</template>