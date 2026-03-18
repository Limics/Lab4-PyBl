<template>
    <div>
      <input type="file" @change="handleFile" />
      <br><br>
      <input v-model="searchQuery" placeholder="Search for substring..." />
      <button @click="filterTable">Filter</button>
      <br><br>
      <table>
        <thead>
          <tr>
            <th v-for="(col, index) in columns" :key="index">{{ col }}</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(row, rowIndex) in displayData.slice(1)" :key="rowIndex">
            <td v-for="(cell, cellIndex) in row" :key="cellIndex">{{ cell }}</td>
            <td>
              <button @click="getReport(row, rowIndex)">获取综合评价报告</button>
            </td>
          </tr>
        </tbody>
      </table>
  
      <div v-if="modalVisible" class="modal-overlay" @click="modalVisible = false">
        <div class="modal-content" @click.stop>
          <h2>综合评价报告</h2>
          <pre>{{ reportContent }}</pre>
          <button @click="modalVisible = false">关闭</button>
        </div>
      </div>
    </div>
  </template>
  
  <script>
  import { ref } from 'vue';
  import * as XLSX from 'xlsx';
  
  export default {
    setup() {
      const originalData = ref([]);
      const displayData = ref([]);
      const searchQuery = ref('');
      const columns = ref([]);
      const modalVisible = ref(false);
      const reportContent = ref('');
  
      const handleFile = (e) => {
        const file = e.target.files[0];
        const reader = new FileReader();
        reader.onload = (event) => {
          const data = new Uint8Array(event.target.result);
          const workbook = XLSX.read(data, { type: 'array' });
          const firstSheetName = workbook.SheetNames[0];
          const worksheet = workbook.Sheets[firstSheetName];
          const jsonData = XLSX.utils.sheet_to_json(worksheet, { header: 1 });
  
          originalData.value = jsonData;
          displayData.value = jsonData;
          columns.value = jsonData[0];
        };
        reader.readAsArrayBuffer(file);
      };
  
      const filterTable = () => {
        const query = searchQuery.value.toLowerCase();
        const header = originalData.value[0];
        const filteredData = originalData.value.slice(1).filter((row) =>
          row.some((cell) => cell && cell.toString().toLowerCase().includes(query))
        );
  
        // Add the header back to the filtered data
        displayData.value = [header, ...filteredData];
      };
  
      const getReport = (row, rowIndex) => {
        const name = row[0];
        const point = row[5];
        const content = `根据以下景区名称及评分，帮我生成一份有关该景区的综合评价报告，名称：${name}，评分：${point}`;
        
        const url = 'https://ai-maas.wair.ac.cn/maas/v1/chat/completions';
        const params = {
          model: 'taichu_llm',
          messages: [{"role": "user", "content": content}],
          stream: false
        };
        const headers = {
          'Authorization': 'Bearer xjoipcni3xd1id677dgme1md',
          'Content-Type': 'application/json'
        };
  
        fetch(url, {
          method: 'POST',
          headers: headers,
          body: JSON.stringify(params)
        })
        .then(response => {
          if (!response.ok) {
            throw new Error(`Request failed with status ${response.status}`);
          }
          return response.json();
        })
        .then(data => {
          reportContent.value = data.choices[0].message.content;
          modalVisible.value = true;
        })
        .catch(error => {
          alert(`Request failed: ${error}`);
        });
      };
  
      return {
        handleFile,
        filterTable,
        getReport,
        originalData,
        displayData,
        searchQuery,
        columns,
        modalVisible,
        reportContent
      };
    }
  };
  </script>
  
  <style scoped>
  table {
    width: 100%;
    border-collapse: collapse;
  }
  
  th, td {
    border: 1px solid #000;
    padding: 8px;
    text-align: left;
  }
  
  /* Modal styles */
  .modal-overlay {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(0, 0, 0, 0.5);
    display: flex;
    justify-content: center;
    align-items: center;
  }
  
  .modal-content {
    background: #fff;
    padding: 20px;
    border-radius: 5px;
    width: 80%;
    max-width: 600px;
    max-height: 80%;
    overflow-y: auto; /* Enable vertical scrolling */
  }
  </style>
  