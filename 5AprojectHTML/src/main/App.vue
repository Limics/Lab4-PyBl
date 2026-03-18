<script setup>

import { onMounted, ref } from "vue";
import { ElMessage } from 'element-plus';
import { ArrowRight } from '@element-plus/icons-vue';
import { useRoute, useRouter } from 'vue-router';

const route = useRoute();
const router = useRouter();

onMounted(() => {
});

</script>

<template>
  <div style="min-width: 1024px; width: 100%; height: 100%;">
    <BaseHeader @response="(e) => {
      this.$router.push(e);
    }"/>
      <div style="display: flex; width: 100%;">
        <BaseSide  @response="(e) => {
          this.$router.push(e);
        }"/>
        <div style="width: 100%;">
          <el-breadcrumb :separator-icon="ArrowRight" style="margin: 20px 20px;" >
            <el-breadcrumb-item
              v-for="(route, index) in routes"
              :key="index"
              :to="route.path"
            >
              {{ route.name }}
            </el-breadcrumb-item>
          </el-breadcrumb>
          <div style="width: 100%; ; display: flex; justify-content: center; align-items: center;">
            <RouterView />
          </div>
        </div>
      </div>
    </div>
</template>
  
<style>
#app {
  text-align: flex;
  color: var(--ep-text-color-primary);
  margin: 0 0;
  padding: 0 0;
}

.element-plus-logo {
  width: 50%;
}
</style>
