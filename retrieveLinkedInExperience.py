from selenium import webdriver
from parsel import Selector
from selenium.webdriver.chrome.options import Options
import sys
import json
from webdriver_manager.chrome import ChromeDriverManager

chrome_options = Options()
chrome_options.add_argument('--headless')
chrome_options.add_argument('--no-sandbox')
chrome_options.add_argument('--disable-dev-shm-usage')

data = json.loads(sys.argv[1])

driver = webdriver.Chrome(ChromeDriverManager().install(),options=chrome_options)
driver.get('https://www.linkedin.com')

username = driver.find_element_by_id('session_key')
username.send_keys(data['email'])

password = driver.find_element_by_id('session_password')
password.send_keys(data['password'])

log_in_button = driver.find_element_by_class_name('sign-in-form__submit-button')
log_in_button.click()

driver.get('https://www.google.com/search?q=site%3Alinkedin.com%2Fin%2F+AND+"'+data['fullname']+'"')

linkedin_url = driver.find_elements_by_xpath('//div[@class="r"]//a')
linkedin_urls = [ url.get_attribute('href') for url in linkedin_url]

if not linkedin_urls:
    print(' try again ')
    exit()

driver.get(linkedin_urls[0])
driver.implicitly_wait(10) 

driver.execute_script("window.scrollTo(0, 1500)")
driver.implicitly_wait(100)

driver.execute_script("window.scrollTo(0, 1500)")

sel = Selector(text=driver.page_source)

tempRole = sel.xpath('//a[@data-control-name="background_details_company"]/div[2]/h3/text()').getall()
role = []
for index, eachRole in enumerate(tempRole):
    if (eachRole.strip()):
        role.append(eachRole.strip())

tempCompany = sel.xpath('//a[@data-control-name="background_details_company"]/div[2]/p[2]/text()').getall()
company = []
for index, eachCompany in enumerate(tempCompany):
    if (eachCompany.strip()):
        company.append(eachCompany.strip())

tempPeroid = sel.xpath('//a[@data-control-name="background_details_company"]/div[2]/div/h4/span[2]/text()').getall()
period = []
for index, eachPeriod in enumerate(tempPeroid):
    if (eachPeriod.strip()):
        period.append(eachPeriod.strip())

tempLocation = sel.xpath('//a[@data-control-name="background_details_company"]/div[2]/h4/span[2]/text()').getall()
location = []
for index, eachLocation in enumerate(tempLocation):
    if (eachLocation.strip()):
        location.append(eachLocation.strip())

print(' -------- find all professional details below -------- ')

for index, eachCompany in enumerate(tempCompany):
    if (len(role) > index):
        print(' ---- '+str(index+1)+' --- ')
        print(role[index])
        print(company[index])
        print(period[index])
        print(location[index])

tempCollege = sel.xpath('//a[@data-control-name="background_details_school"]/div[2]/div/h3/text()').getall()
tempProgram = sel.xpath('//a[@data-control-name="background_details_school"]/div[2]/div/p[1]/span[2]/text()').getall()
tempDept = sel.xpath('//a[@data-control-name="background_details_school"]/div[2]/div/p[2]/span[2]/text()').getall()
tempGrade = sel.xpath('//a[@data-control-name="background_details_school"]/div[2]/div/p[3]/span[2]/text()').getall()
tempPeriod = sel.xpath('//a[@data-control-name="background_details_school"]/div[2]/p[1]/span[2]/time/text()').getall()

print(' -------- find all education details below -------- ')

college = []
for index, eachCollege in enumerate(tempCollege):
    if (eachCollege.strip()):
        college.append(eachCollege.strip())

program = []
for index, eachProgram in enumerate(tempProgram):
    if (eachProgram.strip()):
        program.append(eachProgram.strip())

dept = []
for index, eachDept in enumerate(tempDept):
    if (eachDept.strip()):
        dept.append(eachDept.strip())

grade = []
for index, eachGrade in enumerate(tempGrade):
    if (eachGrade.strip()):
        grade.append(eachGrade.strip())

period = []
for index, eachPeriod in enumerate(tempPeriod):
    if (eachPeriod.strip()):
        period.append(eachPeriod.strip())

for index, eachCompany in enumerate(tempCompany):
    if (len(college) > index):
        print(' ---- '+str(index+1)+' --- ')
        if (len(college) > index):
            print(college[index])
        if (len(program) > index):
            print(program[index])
        if (len(dept) > index):
            print(dept[index])
        if (len(grade) > index):
            print(grade[index])
        if (len(period) > (((index+1)*2)-2)):
            print(period[((index+1)*2)-2]+' - '+period[((index+1)*2)-1])

certification = sel.xpath('//div[@class="pv-certifications__summary-info"]/h3/text()').getall()
print(' -- certification -- ')
print(certification)

driver.quit()