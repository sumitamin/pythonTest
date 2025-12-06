from selenium import webdriver
from parsel import Selector

driver = webdriver.Chrome('./chromedriver')

driver.get('https:www.expertrons.com')

sel = Selector(text=driver.page_source)

background_details_company = sel.xpath('//div[@class="elementor-widget-wrap"]')
print(background_details_company)

for each_detail in background_details_company:
    print(each_detail.data)
    inner_data = each_detail.xpath('//div[@id="home"]')
    print(inner_data)

background_details_company = sel.xpath('//div[@class="elementor-widget-wrap"]/div')
print(background_details_company)