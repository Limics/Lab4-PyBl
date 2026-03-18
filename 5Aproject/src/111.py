import requests
from bs4 import BeautifulSoup
import pandas as pd

# 伪装成浏览器的请求头
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Accept-Encoding': 'gzip, deflate, br',
    'Connection': 'keep-alive',
    'Content-Type': 'application/x-www-form-urlencoded'
    
}

# POST 请求的 URL 和表单数据
post_url = "https://www.mct.gov.cn/mctso/s?qt=5A%E7%BA%A7%E6%99%AF%E5%8C%BA&siteCode=bm23000001&tab=all&toolsStatus=1"
data = {
    'qt': '5A景区',
    'siteCode': 'bm23000001',
    'tab': 'all',
    'toolsStatus': '1'
}

# 创建会话
session = requests.Session()
response = session.post(post_url, headers=headers)
soup = BeautifulSoup(response.content, 'html.parser')

txt_filename = 'scenic_info.txt'
# with open(txt_filename, 'w', encoding='utf-8') as file:
#    file.write(response.text)

try:
    with open(txt_filename, 'w', encoding='utf-8') as file:
        file.write(response.text)
    print(f"响应内容已保存到 {txt_filename} 文件中")
except IOError as e:
    print(f"写入文件时发生错误: {e}")

print(f"响应内容已保存到 {txt_filename} 文件中")


# 爬取景区信息的函数
def get_scenic_info(soup):
    scenic_info_list = []
    table_body = soup.find('div', class_='el-table__body-wrapper')
    
    if table_body:
        rows = table_body.find_all('tr', class_='el-table__row')
        for row in rows:
            cells = row.find_all('td')
            name = cells[0].text.strip()
            region = cells[1].text.strip()
            rating = cells[2].text.strip()
            year = cells[3].text.strip()
            scenic_info_list.append({
                'Name': name,
                'Region': region,
                'Rating': rating,
                'Year': year
            })
    else:
        print("没有找到表格体")
    
    return scenic_info_list

# 处理第一页
scenic_info = get_scenic_info(soup)

# 找到分页部分并处理其他页面
pagination = soup.find('div', class_='paginationjs')
if pagination:
    pages = pagination.find_all('a')
    for page in pages:
        if 'href' in page.attrs:
            next_page_url = page['href']
            response = session.get(next_page_url, headers=headers)
            soup = BeautifulSoup(response.content, 'html.parser')
            scenic_info.extend(get_scenic_info(soup))

# 将数据保存到 Excel 文件
df = pd.DataFrame(scenic_info)
excel_filename = 'scenic_info.xlsx'
df.to_excel(excel_filename, index=False)

print(f"数据已保存到 {excel_filename} 文件中")
