from selenium import webdriver
from parsel import Selector
from selenium.webdriver.chrome.options import Options

chrome_options = Options()
chrome_options.add_argument('--headless')
chrome_options.add_argument('--no-sandbox')
chrome_options.add_argument('--disable-dev-shm-usage')

# driver = webdriver.Chrome('/home/ubuntu/linkedInExperience/chromedriver',chrome_options=chrome_options)
driver = webdriver.Chrome('./chromedriver',options=chrome_options)
driver.get('https://www.linkedin.com')

username = driver.find_element_by_id('session_key')
username.send_keys('sumitamin04@gmail.com')

password = driver.find_element_by_id('session_password')
password.send_keys('thacarter4')

log_in_button = driver.find_element_by_class_name('sign-in-form__submit-button')
log_in_button.click()

driver.get('https:www.google.com/search?q=site%3Alinkedin.com%2Fin%2F+AND+"sumit+amin"')

linkedin_url = driver.find_elements_by_xpath('//div[@class="r"]//a')
# linkedin_urls = driver.find_elements_by_class_name('r')
linkedin_urls = [ url.get_attribute('href') for url in linkedin_url]
driver.get(linkedin_urls[0])

# sel = Selector(text=driver.page_source) 
# background_details_company = sel.css('a[class="ember-view"]')
# print(background_details_company)

background_details_company = driver.find_elements_by_xpath('//a[@class="ember-view"]/div[2]/h3').text
print(background_details_company)

# background_details_company = driver.find_elements_by_xpath('//a[@class="ember-view"]')
# print(background_details_company)

# for each_background in background_details_company:
    # for each_background_detail in each_background:
    # background_details_title = each_background.find_elements_by_xpath('.//div[2]/h3').text
    # background_details_title = each_background.xpath('//div[1]/h3/text()').extract_first()
    # print(each_background)
# background_details_company = sel.xpath('//a[@id="ember416"]')
# background_details_company = sel.xpath('//a[@data-control-name="background_details_company"]')
# print(background_details_company)

# for company_detail in background_details_company:
    

# background_details_school = sel.xpath('//a[@data-control-name="background_details_school"]').extract_first()

driver.quit()