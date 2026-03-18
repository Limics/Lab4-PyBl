<template>
  <div>
    <!-- 中心容器 -->
    <div class="center-container">
      <!-- 第一个图表 -->
      <div ref="chart1" class="chart"></div>
      <!-- 第二个图表 -->
      <div ref="chart2" class="chart"></div>
      <!-- 第三个图表 -->
      <div ref="chart3" class="chart"></div>
    </div>
  </div>
</template>

<script>
import { onMounted, ref } from 'vue';
import * as echarts from 'echarts';
import * as XLSX from 'xlsx';

export default {
  name: 'EChartsExample',
  setup() {
    const chart1 = ref(null);
    const chart2 = ref(null);
    const chart3 = ref(null);
    const firstRow = ref([]);
    let excelData = [];

    // 读取Excel文件内容
    const readExcel = () => {
      fetch('./tourist_spots.xlsx')
        .then(response => response.arrayBuffer())
        .then(data => {
          const workbook = XLSX.read(data, { type: 'array' });
          const sheetName = workbook.SheetNames[0];
          const sheet = workbook.Sheets[sheetName];
          excelData = XLSX.utils.sheet_to_json(sheet, { header: 1 });
          if (excelData.length > 0) {
            firstRow.value = excelData[0];
          }
        });
    };

    // 初始化图表
    onMounted(() => {
      readExcel();

      if (chart1.value && chart2.value && chart3.value) {
        const myChart1 = echarts.init(chart1.value);
        const myChart2 = echarts.init(chart2.value);
        const myChart3 = echarts.init(chart3.value);

        const option1 = {
          title: {
            text: '各地区 5A 景区数量'
          },
          tooltip: {},
          legend: {
            data: ['数量']
          },
          xAxis: {
            data: ['北京', '天津', '河北', '山西', '内蒙古', '辽宁', '吉林', '黑龙江', '上海', '江苏',
             '浙江', '安徽', '福建', '江西', '山东', '河南', '湖北', '湖南', '广东', '广西', '海南', '重庆',
              '四川', '贵州', '云南', '西藏', '陕西', '甘肃', '青海', '宁夏', '新疆', '新疆生产建设兵团']
          },
          yAxis: {},
          series: [
            {
              name: '数量',
              type: 'bar',
              data: [9, 2, 12, 10, 7, 7, 8, 6, 5, 25, 21, 13, 11, 14, 15, 16, 15, 12, 15, 10,
               7, 12, 17, 9, 10, 5, 13, 7, 4, 5, 15, 2],
              itemStyle: {
                emphasis: {
                  color: '#32a5f2', // 鼠标悬停时的颜色
                  borderColor: '#1e88e5', // 鼠标悬停时的边框颜色
                  borderWidth: 2 // 鼠标悬停时的边框宽度
                }
              }
            }
          ]
        };

        const option2 = {
          title: {
            text: '各年份新确立景区数量'
          },
          tooltip: {},
          legend: {
            data: ['数量']
          },
          xAxis: {
            data: [2007,2009,2010,2011,2012,2013,2014,2015,2016,2017,2018,2019,2020,2021,2022,2024]
          },
          yAxis: {},
          series: [
            {
              name: '数量',
              type: 'bar',
              data: [45, 1, 9, 30, 18, 18, 5, 22, 8, 16, 6, 15, 12, 3, 8, 14],
              itemStyle: {
                emphasis: {
                  color: '#32a5f2',
                  borderColor: '#1e88e5',
                  borderWidth: 2
                }
              }
            }
          ]
        };
        
        const option3 = {
          title: {
            text: '景区评分分布'
          },
          tooltip: {},
          legend: {
            data: ['数量']
          },
          xAxis: {
            data: [5, 4.9, 4.8, 4.7, 4.6, 4.5, 4.4, 4.3, 4.2, 4.1, 4, 3.9, 3.8, 3.7, 3.6,'暂无评价']
          },
          yAxis: {},
          series: [
            {
              name: '数量',
              type: 'bar',
              data: [4, 1, 12, 56, 84, 67, 37, 25, 11, 4, 2, 3, 1, 1, 1, 31],
              itemStyle: {
                emphasis: {
                  color: '#32a5f2',
                  borderColor: '#1e88e5',
                  borderWidth: 2
                }
              }
            }
          ]
        };

        myChart1.setOption(option1);
        myChart2.setOption(option2);
        myChart3.setOption(option3);

        // 添加点击事件监听
        myChart1.on('click', (params) => {
          const result = searchExcelData(params.name);
          alert(`图表1 - ${params.name}: ${params.value}\n\n对应内容:\n${result}`);
        });

        myChart2.on('click', (params) => {
          const result = searchExcelData(params.name);
          alert(`图表2 - ${params.name}: ${params.value}\n\n对应内容:\n${result}`);
        });

        myChart3.on('click', (params) => {
          const result = searchExcelData(params.name);
          alert(`图表3 - ${params.name}: ${params.value}\n\n对应内容:\n${result}`);
        });
      }
    });

    // 根据点击的值查找对应的Excel数据
    const searchExcelData = (name) => {
      const matchedRows = excelData.filter(row => row.some(cell => cell == name));
      const result = matchedRows.map(row => row[0]).join(', ');
      return result || '未找到对应内容';
    };

    return {
      chart1,
      chart2,
      chart3,
      firstRow
    };
  }
};
</script>

<style scoped>
/* 中心容器样式 */
.center-container {
  display: flex;
  flex-direction: column; /* 使其子元素垂直排列 */
  justify-content: center;
  align-items: center;
}
/* 图表样式 */
.chart {
  width: 600px;
  height: 400px; /* 调整图表的高度 */
  margin-bottom: 20px; /* 调整图表之间的间距 */
}
/* 第一行内容样式 */
.first-row-content {
  margin-top: 20px;
}
</style>
