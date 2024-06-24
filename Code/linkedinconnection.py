#Code for Linkedin Connection

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time
from tablebuilder import *
import credentials as cr

search_query= cr.position+" "+cr.company
# Create ChromeOptions object
# chrome_options = webdriver.ChromeOptions()
print(search_query)
# chrome_options.add_argument("--no-sandbox") # Bypass OS security model
# chrome_options.add_arguments = {'user-data-dir':'/Users/Harsh/Library/Application Support/Google/Chrome/Profile 1'}

# chrome_options.add_argument('--user-data-dir=/Users/Harsh/Library/Application Support/Google/Chrome')
# chrome_options.add_argument('--profile-directory=Default')
# chrome_options.add_argument(cr.profile)
service = Service()
options = webdriver.ChromeOptions()
driver = webdriver.Chrome(service=service, options=options)
# Instantiate the Chrome driver with the desired options
# driver = webdriver.Chrome(service=Service(cr.chromedriver_path),options=chrome_options)


# Open first tab
# Open LinkedIn in a new tab
driver.execute_script("window.open('about:blank', 'Linkedin');")
driver.switch_to.window("Linkedin")
driver.get("https://www.linkedin.com")
driver.implicitly_wait(5)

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
    username_field = driver.find_element(By.ID, 'session_key')
    password_field = driver.find_element(By.ID, 'session_password')

    # Enter the credentials
    username_field.send_keys(cr.linkedin_email)
    password_field.send_keys(cr.linkedin_password)

    # Submit the form
    password_field.send_keys(Keys.RETURN)
    # Wait for the home page to load
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//*[@id='ember25']")))


    print('Logged in successfully')




# Wait for the page to load
driver.implicitly_wait(5)

# Perform a search for Engineering manager
search_bar = driver.find_element("css selector",'.search-global-typeahead__input')
search_bar.send_keys(search_query)
search_bar.send_keys(Keys.RETURN)
time.sleep(5)

#select people
# people_button = driver.find_element(by=By.XPATH,"//button[text()='People']")
people_button = WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='People']")))
people_button.click()
print("Searched for people of a partcular post")
driver.implicitly_wait(5)

AllEmails=""

#Skip first f pages
if cr.start_page != 1:
    for i in range(1, cr.start_page):
        time.sleep(5)
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        driver.implicitly_wait(1) # Adjust the sleep time as needed
        nextPage = driver.find_element(By.XPATH,"//*[@class='artdeco-pagination__button artdeco-pagination__button--next artdeco-button artdeco-button--muted artdeco-button--icon-right artdeco-button--1 artdeco-button--tertiary ember-view']")
        nextPage.click()
        driver.implicitly_wait(2)

for i in range(cr.start_page, cr.start_page+cr.limit):
    print("Page"+str(i))
    time.sleep(5)
    for i in range(1,11):
        try:
            connection= driver.find_element(By.XPATH,"(//*[@class='artdeco-button__text' and text()='Connect'])["+str(i)+"]")
            connection.click()
            # time.sleep(1000)
            learnwhy=False
            try:
                addnote = driver.find_element(By.XPATH,"//*[@class='ember-text-field ember-view mb3']")
                learnwhy=True   
            except Exception:
                learnwhy=False
            if learnwhy:
                cancel= driver.find_element(By.XPATH,"//*[@class='artdeco-modal__dismiss artdeco-button artdeco-button--circle artdeco-button--muted artdeco-button--2 artdeco-button--tertiary ember-view']")
                cancel.click()
            else:
                addnote= driver.find_element(By.XPATH,"//*[@class='artdeco-button__text' and text()='Add a note']")
                addnote.click()
                driver.implicitly_wait(1)
                messagebox= driver.find_element(By.XPATH,"//*[@id='custom-message']")
                messagebox.send_keys(cr.connection_message)
                sendbutton= driver.find_element(By.XPATH,"//*[@class='artdeco-button artdeco-button--2 artdeco-button--primary ember-view ml1']")
                sendbutton.click()
                
           
        except Exception:
            break
            
    # Scroll to the bottom of the page
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    driver.implicitly_wait(1) # Adjust the sleep time as needed
    nextPage = driver.find_element(By.XPATH,"//*[@class='artdeco-pagination__button artdeco-pagination__button--next artdeco-button artdeco-button--muted artdeco-button--icon-right artdeco-button--1 artdeco-button--tertiary ember-view']")
    nextPage.click()
    driver.implicitly_wait(2)
