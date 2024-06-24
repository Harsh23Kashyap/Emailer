
#Code for multiple mails at beginning (Main Code)

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time
from tablebuilder import *
import credentials as cr
import os 

# Set the search query for finding Engineering managers

search_query= cr.position+" "+cr.company

# Create ChromeOptions object
chrome_options = webdriver.ChromeOptions()

# chrome_options.add_argument("--no-sandbox") # Bypass OS security model
chrome_options.add_argument('--user-data-dir=/Users/Harsh/Library/Application Support/Google/Chrome for Testing')
chrome_options.add_argument('--profile-directory=Profile 1')
service = Service()
driver = webdriver.Chrome(service=service, options=chrome_options)

# Open the second tab - Apollo Task

driver.execute_script("window.open('about:blank', 'Apollo');")
driver.switch_to.window("Apollo")
driver.get("https://app.apollo.io/#/login?redirectTo=https%3A%2F%2Fapp.apollo.io%2F%23%2F")
driver.implicitly_wait(10)
login=False
try:
    element = driver.find_element(By.XPATH, "/html/body/div[2]/div/div[2]/div/div[1]/div/div[2]/div/div[2]/div/form/div[2]/div/div/input")
    print("Apollo logging in procedure")
    login=True
except Exception:
    login=False
    print("Apollo already logged in")

# Check if the element is visible
if login:
# WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//*[@id='o1-input']")))

    apollo_user= driver.find_element(By.XPATH, "/html/body/div[2]/div/div[2]/div/div[1]/div/div[2]/div/div[2]/div/form/div[2]/div/div/input")
    apollo_user.send_keys(cr.apollo_email)
    apollo_pass= driver.find_element(By.XPATH, "//*[@id='current-password']").send_keys(cr.apollo_password)
    driver.find_element(By.XPATH,"/html/body/div[2]/div/div[2]/div/div[1]/div/div[2]/div/div[2]/div/form/div[4]/button").click()
driver.implicitly_wait(3)

# Open first tab
# Open LinkedIn in a new tab
driver.execute_script("window.open('about:blank', 'Linkedin');")
driver.switch_to.window("Linkedin")
driver.get("https://www.linkedin.com")
driver.implicitly_wait(5)

# print(driver.current_url)
# Check if already logged in
loggedin=False
try:
    search_bar = driver.find_element("css selector",'.search-global-typeahead__input')
    loggedin=True
    print('Linkedin Already logged in')
except Exception:
    loggedin=False

if loggedin==False:
    print('Linkedin logging in procedure')
    # Find the login form elements
    time.sleep(5)
    try:
        signIn = driver.find_element(By.XPATH,"/html/body/nav/div/a[2]")
        signIn.click()
       
    except Exception:
        print('Already on Linkedin Sign in page')
    time.sleep(5)
    username_field = driver.find_element(By.XPATH, '//*[@id="username"]')
    password_field = driver.find_element(By.XPATH, '//*[@id="password"]')

    # Enter the credentials
    username_field.send_keys(cr.linkedin_email)
    password_field.send_keys(cr.linkedin_password)

    # Submit the form
    password_field.send_keys(Keys.RETURN)
    # Wait for the home page to load
    driver.implicitly_wait(5)
    # WebDriverWait(driver, 50).until(EC.visibility_of_element_located((By.XPATH, "//*[@id='ember25']")))


    print('Logged in successfully')



# Wait for the page to load
driver.implicitly_wait(4)

# Perform a search for Engineering manager
search_bar = driver.find_element("css selector",'.search-global-typeahead__input')
search_bar.send_keys(search_query)
search_bar.send_keys(Keys.RETURN)
time.sleep(5)

#select people
# people_button = driver.find_element(by=By.XPATH,"//button[text()='People']")
people_button = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='People']")))
people_button.click()
print("Searched for "+cr.company+" 's "+cr.position)
time.sleep(10)



AllEmails=""
try:
    #Skip first f pages
    if cr.start_page != 1:
        for i in range(1, cr.start_page):
            time.sleep(5)
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            driver.implicitly_wait(1) # Adjust the sleep time as needed
            nextPage = driver.find_element(By.XPATH,"//*[@class='artdeco-pagination__button artdeco-pagination__button--next artdeco-button artdeco-button--muted artdeco-button--icon-right artdeco-button--1 artdeco-button--tertiary ember-view']")
            nextPage.click()
    print("Starting from Page "+str(cr.start_page))
    for i in range(cr.start_page, cr.start_page+cr.limit):
        time.sleep(5)
        selectPeople = driver.find_element(By.XPATH,"//*[@id='linkedin-bulk-tour-select-all']")
        selectPeople.click()
        driver.implicitly_wait(22)
        print("Page "+str(i))
        elementsSelected=False
        try:
            selectEmail = driver.find_element(By.XPATH,'//*[@id="linkedin-bulk-tour-email-contacts"]/button')
            selectEmail.click()
            driver.implicitly_wait(2)
            try:
                warningmsg = driver.find_element(By.XPATH,"/html/body/div[17]/div[2]/div/div/div[3]/button/div")
                warningmsg.click()
                driver.implicitly_wait(2)
            except Exception:
                    pass
            elementsSelected=True
        except Exception:
            elementsSelected=False
        if elementsSelected == False:
            print("No element found here ")
        else :
            time.sleep(2)
            print("Getting mail")
            emails = driver.find_element(By.XPATH,'//*[@id="apollo-root-linkedin"]/div/div[2]/div/div[2]/form/div[1]/div[3]/div[2]')
            time.sleep(2)
            # Get the text content of the element
            content = (emails.text).replace("\nBusiness email", ",")
            # Print the content
            AllEmails=AllEmails+" "+content
            print(AllEmails)
            time.sleep(1)
            
            closeButton = driver.find_element(By.XPATH,'//*[@id="apollo-root-linkedin"]/div/div[2]/div/div[1]/div[2]/button[2]/i')
            closeButton.click()
            # closeButton = driver.find_element(By.XPATH,"/html/body/div[17]/div[2]/div/div/div[3]/span/button/div")
            # closeButton.click()
            driver.implicitly_wait(2)
        # Scroll to the bottom of the page
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        driver.implicitly_wait(2) # Adjust the sleep time as needed
        nextPage = driver.find_element(By.XPATH,"//*[@class='artdeco-pagination__button artdeco-pagination__button--next artdeco-button artdeco-button--muted artdeco-button--icon-right artdeco-button--1 artdeco-button--tertiary ember-view']")
        nextPage.click()
        driver.implicitly_wait(2)
except Exception:
    pass
# ListOfPeople= tablebuilder(string=AllEmails, companymail=cr.companymail)
# print(ListOfPeople)
# mds.list=ListOfPeople

