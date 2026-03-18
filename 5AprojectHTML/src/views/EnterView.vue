<script setup>
import { onMounted, ref } from "vue";
const redirectToMain = () => {
  window.location.href = "/main/";

};

onMounted(() => {
  const enterButton = document.getElementById("enter-button");
  enterButton.addEventListener("click", redirectToMain);
});
</script>

<template>
    <div style="display: flex; justify-content: center; align-items: center;">
      <el-button size="large" id="enter-button" style="width: 400px; height: 150px; font-size: 36px">Enter</el-button>
    </div>
</template>
  
<style>
@media (min-width: 1024px) {
  .about {
    min-height: 100vh;
    display: flex;
    align-items: center;
  }
}
</style>