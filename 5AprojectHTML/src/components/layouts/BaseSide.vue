<script setup>
import { nextTick, onMounted, ref, defineProps } from 'vue'
import {
  Location,
  Document,
  Menu as IconMenu,
  Setting,
} from '@element-plus/icons-vue'
import { ElButton, ElInput } from 'element-plus';
import { ElMessage } from 'element-plus';
import { defineEmits } from 'vue';

const props = defineProps();

const isCollapse = ref(true)
const groupList = ref([]);

const emit = defineEmits(['response']);

const route = (address) => {
  emit("response", address);
};

onMounted(() => {
  groupList.value = [
    {
      name: "5A景区分析与统计",
      items: [
      {
          name: "基础信息统计",
          address: "/main/views/binary/statistics"
        },
        {
          name: "景区分析",
          address: "/main/views/binary/analyze"
        },
        {
          name: "推荐景区",
          address: "/main/views/binary/recommended"
        }
      ],
    },
  ]
});

</script>

<template>
  <el-menu default-active="2" class="el-menu-vertical-demo" :collapse="isCollapse">
  <el-menu-item index="0" @click="isCollapse = !isCollapse">
    <el-icon v-if="isCollapse">
      <ArrowRightBold />
    </el-icon>
    <el-icon v-else>
      <ArrowLeftBold />
    </el-icon>
    <template #title>菜单</template>
  </el-menu-item>
    <el-sub-menu v-for="group in groupList" :index="(groupList.indexOf(group) + 1).toString()">
      <template #title>
        <el-icon>
          <MessageBox />
        </el-icon>
        <span>{{ group.name }}</span>
      </template>
      <el-menu-item v-for="item in group.items" :index="(groupList.indexOf(group) + 1).toString() * 10 + (group.items.indexOf(item) + 1).toString()" @click="route(item.address)">
        <el-icon>
          <Document />
        </el-icon>
        <template #title>
          {{ item.name }}
        </template>
      </el-menu-item>
    </el-sub-menu>


    <!-- <el-menu-item v-if="state === 1" >
        <el-icon>
          <Document />
        </el-icon>
        <span>Current</span>
      </el-menu-item>
      <el-sub-menu 
        v-for="group in groupList" :allow-drop="true" :allow-drag="true"
        :index="(groupList.indexOf(group) + 1).toString()" draggable="true">
        <template #title>
          <el-icon>
            <MessageBox />
          </el-icon><span>{{ group.text }}</span>
          <el-icon v-if="!isCollapse" style="margin-left: 10px" @click="handleGroupClose(group)">
            <Close />
          </el-icon>
        </template>
        <el-menu-item-group>
          <template #title v-if="isCollapse"><span>{{ group.text }}</span></template>
          <el-menu-item draggable="true" v-for="item in group.child" :index="(groupList.indexOf(group) + 1) + '-' + (group.child.indexOf(item) + 1)">
            <el-icon>
              <Document />
            </el-icon>{{ item.text }}
            <el-icon style="margin-left: 10px" @click="handleItemClose(group, item)">
              <Close />
            </el-icon>
          </el-menu-item>
        </el-menu-item-group>
      </el-sub-menu> -->

    <!-- <div v-if="!isCollapse">
        <el-button v-if="!inputVisible" style="margin-top: 10px;" type="default" size="default" class="w-30"
          @click="showInput">
          + New Group
        </el-button>
        <el-input v-else style="margin-top: 10px;" type="default" size="default" class="w-30" ref="InputRef"
          v-model="inputValue" @keyup.enter="handleInputConfirm" @blur="handleInputConfirm">
        </el-input>
      </div> -->

  </el-menu>
</template>

<style>
.el-menu-vertical-demo:not(.el-menu--collapse) {
  width: 300px;
  min-height: 400px;
}
</style>