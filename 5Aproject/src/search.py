import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 创建一个新的Chrome浏览器会话
driver = webdriver.Chrome()  # 如果chromedriver不在系统路径中，需要指定其路径
driver.maximize_window()  # 最大化浏览器窗口

# 导航到网页
driver.get("https://www.ctrip.com/")  # 替换为你要访问的网页

# 找到搜索框的元素
search_box = driver.find_element(By.ID, "_allSearchKeyword")

# 在搜索框中输入内容
search_query = "故宫博物院"
search_box.send_keys(search_query)

# 等待下拉列表出现
WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.ID, "_allSearchResult"))
)

# 使用XPath定位并点击目标元素
element = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '//a[@word="故宫博物院"]'))
)
element.click()

windows = driver.window_handles

driver.switch_to.window(windows[1])

# 等待几秒钟以便加载搜索结果（根据需要调整时间）
time.sleep(5)


driver.close()

# 切换回原来的窗口
driver.switch_to.window(windows[0])

time.sleep(5)

# 这里可以添加更多代码来处理新页面上的内容

# 关闭浏览器

driver.quit()