<script setup>
import { reactive, ref, defineEmits } from 'vue';
import { toggleDark } from "@/composables";

const emit = defineEmits(['response']);

const route = (address) => {
  emit("response", address);
};


</script>

<template>
  <el-menu class="el-menu-demo" mode="horizontal" :ellipsis="false">
    <el-menu-item index="1" @click="route('/main/')">5A景区的统计与分析</el-menu-item>
    <div style="flex-grow: 1" />
    <el-menu-item index="5" @click="toggleDark()">
      <el-button text  class="border-none bg-transparent cursor-pointer" style="height: var(--ep-menu-item-height);">
        <!-- <i inline-flex i="dark:ep-moon ep-sunny" /> -->
        <el-icon><Moon></Moon></el-icon>
      </el-button>
    </el-menu-item>
  </el-menu>
</template>

<style>
.flex-grow {
  flex-grow: 1;
}

.el-button--text {
  margin-right: 15px;
}
</style>