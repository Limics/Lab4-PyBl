import requests
import json
import pandas as pd


# API URL
url = "https://www.mct.gov.cn/tourism/api/content/getContentListByDirId"

# 请求头
headers = {
    'Accept': 'application/json, text/javascript, */*; q=0.01',
    'Accept-Encoding': 'gzip, deflate, br, zstd',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
    'Connection': 'keep-alive',
    'Content-Type': 'application/json;charset=UTF-8',
    'Host': 'www.mct.gov.cn',
    'Origin': 'https://file.so-gov.cn',
    'Referer': 'https://file.so-gov.cn/',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'cross-site',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36 Edg/125.0.0.0',
    'sec-ch-ua': '"Microsoft Edge";v="125", "Chromium";v="125", "Not.A/Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"'
}

data_list = []

for num in range(1,69):

# 请求体（根据实际需要调整）
    payload = {
        "directoryId" : "4" ,
        "page" : num ,
        "searchList" : [] ,
        "size" : 5
        
    }

    # 发送POST请求
    response = requests.post(url, headers=headers, json=payload)

    # 检查响应状态码
    if response.status_code == 200:
        
        # 解析JSON数据
        data = response.json()
        
        # 假设数据在data['list']中
        scenic_spots = data['data']['contentList']['content']
        data_list.extend(scenic_spots)
        # 打印或处理提取的数据
        for spot in scenic_spots:
            name = spot.get('name')
            region = spot.get('provinceName')
            level = spot.get('gradesName')
            year = spot.get('year')
            print(f"名称: {name}, 地区: {region}, 级别: {level}, 年份: {year}")
            
        # 创建 DataFrame 对象
       

    else:
        print(f"请求失败，状态码: {response.status_code}")


df = pd.DataFrame(data_list)

# 选择需要的列
df = df[['name', 'year', 'gradesName', 'provinceName']]

df.columns = ['景区名称', '评定年份', '级别', '地区']

# 设置 Excel 文件名
excel_file = 'tourist_spots.xlsx'

# 写入 Excel 文件
df.to_excel(excel_file, index=False, engine='openpyxl')

print(f"数据已写入到 {excel_file}")