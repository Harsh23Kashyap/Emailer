#Code to send unsuccessful mails
from selenium.webdriver.chrome.service import Service

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time
import tablebuilder as tb
import credentials as cr
import os 
# Example data list
# data= tablebuilder(string=email_list, companymail=cr.company)
# print(data)
data=tb.runmailer()
print(data)
# Create ChromeOptions object
chrome_options = webdriver.ChromeOptions()

# chrome_options.add_argument("--no-sandbox") # Bypass OS security model
chrome_options.add_argument('--user-data-dir=/Users/Harsh/Library/Application Support/Google/Chrome for Testing')
chrome_options.add_argument('--profile-directory=Profile 1')
service = Service()
driver = webdriver.Chrome(service=service, options=chrome_options)


# Open Gmail
driver.execute_script("window.open('about:blank', 'Gmail');")
# driver.switch_to.window(driver.window_handles[1])
driver.switch_to.window("Gmail")
driver.get("https://mail.google.com")
driver.implicitly_wait(10)
signin = False
try:
    element = driver.find_element(By.XPATH,"/html/body/header/div/div/div/a[2]")
    element.click()
    driver.implicitly_wait(2)
except Exception:
    signin=False


login=False
try: 
    username_field = driver.find_element(By.ID,"identifierId")
    login=False
except:
    login=True

if login == False:
    # Sign in to Gmail (you may need to adjust the element locators based on your Gmail layout)
    username_field = driver.find_element(By.ID,"identifierId")
    username_field.send_keys(cr.email)  # Replace with your Gmail email address
    username_field.send_keys(Keys.RETURN)

    # Wait for the password field to appear and enter your password (you may need to adjust the element locator)
    driver.implicitly_wait(5)  # Increase or decrease the wait time as needed
    password_field = driver.find_element(By.XPATH,"//*[@id='password']/div[1]/div/div[1]/input")
    password_field.send_keys(cr.password)  # Replace with your Gmail password
    password_field.send_keys(Keys.RETURN)


driver.implicitly_wait(5)
count=0
# Compose and send emails for each person in the data list
for entry in data:
    count=count+1
    first_name = entry[0]
    company = entry[1]
    email = entry[2]
    try:
        alreadyopened=driver.find_element(By.XPATH,"//*[@class='Ha']")
        alreadyopened.click()
    except Exception:
        pass
    try:
        # Click on the "Compose" button
        compose_button = driver.find_element("css selector","div.z0 div.T-I.T-I-KE.L3")
        compose_button.click()
        driver.implicitly_wait(2)
        # Fill in the email fields
        to_field = driver.find_element(By.XPATH,"//*[@class='agP aFw']")
        to_field.send_keys(email)
        driver.implicitly_wait(2)
        subject_field = driver.find_element(By.XPATH,"//input[@name='subjectbox']")
        if(cr.jobID[2]==False):
            subject_field.send_keys(f"{cr.subject[count%(len(cr.subject))]}")
        else:
            subject_field.send_keys(f"{cr.subject[count%(len(cr.subject))]}"+f"{cr.jobID[0]}"+f"{cr.jobID[1]}")
        driver.implicitly_wait(2)
        body_field = driver.find_element("css selector","div.Am.Al.editable.LW-avf.tS-tW")
        body_field.send_keys(f"Greetings {first_name},\n\n{cr.body[count%(len(cr.body))]}")
        driver.implicitly_wait(2)
        # Send the email /html/body/div[141]/div[3]/button[1]
        if cr.schedule == False:
            send_button = driver.find_element("css selector","div.T-I.J-J5-Ji.aoO.v7.T-I-atl.L3")
            send_button.click()
        else:
            send_button = driver.find_element(By.XPATH,"//*[@class='T-I J-J5-Ji hG T-I-atl L3']")
            send_button.click()
            schedule_button = driver.find_element(By.XPATH,"//*[@class='q8NmZb J-M jQjAxd']")
            schedule_button.click()
            schedulepossible=True
            try:
                got_button = driver.find_element(By.XPATH,"/html/body/div[38]/div[3]/button[1]")
                got_button.click()
                schedulepossible=False
            except:
                schedulepossible=True
            driver.implicitly_wait(5)
            if schedulepossible:
                if cr.time=="Monday":
                    timer = driver.find_element(By.XPATH,"(//*[@class='Aj'])[3]") #Monday
                else:
                    timer = driver.find_element(By.XPATH,"(//*[@class='Aj'])[2]") #morning
                timer.click()
            else:
                cr.schedule = False
                send_button = driver.find_element("css selector","div.T-I.J-J5-Ji.aoO.v7.T-I-atl.L3")
                send_button.click()

        print("Successful Email for "+ first_name+" -> "+email)
    except Exception:
        print("Unsuccesful Email for "+ first_name+" -> "+email)
    
    time.sleep(2)

# Close the browser
driver.quit()