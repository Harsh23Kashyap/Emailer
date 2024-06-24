# Use this if linkedinPart done and mail part left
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


# Create ChromeOptions object
chrome_options = webdriver.ChromeOptions()

chrome_options.add_argument("--no-sandbox") # Bypass OS security model
chrome_options.add_argument('--user-data-dir=/Users/Harsh/Library/Application Support/Google/Chrome')
# chrome_options.add_argument('--profile-directory=Default')
chrome_options.add_argument(cr.profile)
# Instantiate the Chrome driver with the desired options
driver = webdriver.Chrome(service=Service(cr.chromedriver_path),options=chrome_options)



##MAIL CODE Starts
#  data list
data=[['Sandipa', 'atlassian.com', 'ssharma6@atlassian.com'], ['Ashish', 'atlassian.com', 'asaxena@atlassian.com'], ['Prerna', 'atlassian.com', 'prao@atlassian.com'], ['Sudhir', 'atlassian.com', 'sgopinath@atlassian.com'], ['Shubham', 'atlassian.com', 'sgupta5@atlassian.com'], ['Anjali', 'atlassian.com', 'achawla@atlassian.com'], ['Harsha', 'atlassian.com', 'hhegde@atlassian.com'], ['Sushrut', 'atlassian.com', 'sjoshi5@atlassian.com'], ['Moinuddin', 'atlassian.com', 'mquadri@atlassian.com'], ['Viraj', 'atlassian.com', 'vsinha@atlassian.com'], ['Prerna', 'atlassian.com', 'prao@atlassian.com'], ['Inderjeet', 'atlassian.com', 'isingh3@atlassian.com'], ['Karthikeyan', 'atlassian.com', 'kpalanisamy@atlassian.com'], ['Vipul', 'atlassian.com', 'vsolanki@atlassian.com'], ['Sudhir', 'atlassian.com', 'sgopinath@atlassian.com'], ['Saloni', 'atlassian.com', 'skhandelwal3@atlassian.com'], ['Chidananda', 'atlassian.com', 'csridhar@atlassian.com'], ['Moinuddin', 'atlassian.com', 'mquadri@atlassian.com'], ['Manish', 'atlassian.com', 'km@atlassian.com'], ['Harshwardhan', 'atlassian.com', 'hchoudhary@atlassian.com'], ['Jagadeesh', 'atlassian.com', 'jmohan@atlassian.com'], ['Shounak', 'atlassian.com', 'schattaraj@atlassian.com'], ['Praveen', 'atlassian.com', 'padlakha@atlassian.com'], ['Dhaval', 'atlassian.com', 'dmoliya@atlassian.com'], ['Nishank', 'atlassian.com', 'ngupta4@atlassian.com'], ['Adarsh', 'atlassian.com', 'akaithal@atlassian.com'], ['Manjunath', 'atlassian.com', 'mbasaralusrinivasa@atlassian.com'], ['Manu', 'atlassian.com', 'mbamba@atlassian.com'], ['Amit', 'atlassian.com', 'abarjatya@atlassian.com'], ['Sheenam', 'atlassian.com', 'sjindal@atlassian.com'], ['Himanshu', 'atlassian.com', 'hkumar@atlassian.com'], ['Rohit', 'atlassian.com', 'rmathur@atlassian.com'], ['Hemant', 'atlassian.com', 'hagrawal@atlassian.com'], ['Manu', 'atlassian.com', 'mmampilly@atlassian.com'], ['Prasanna', 'atlassian.com', 'pbhat@atlassian.com'], ['Nitish', 'atlassian.com', 'nmalik@atlassian.com'], ['Gaurav', 'atlassian.com', 'gmadaan@atlassian.com'], ['Amit', 'atlassian.com', 'adeshpande@atlassian.com'], ['Vinod', 'atlassian.com', 'vpurohit@atlassian.com'], ['Sabarish', 'atlassian.com', 'siyyappan@atlassian.com'], ['Ramkumar', 'atlassian.com', 'rramakrishnan2@atlassian.com'], ['Yaswanth', 'atlassian.com', 'yl@atlassian.com'], ['Vishakha', 'atlassian.com', 'vvaidya@atlassian.com'], ['Deepak', 'atlassian.com', 'dbiswas@atlassian.com'], ['Vasanth', 'atlassian.com', 'vrajku@atlassian.com'], ['Yatin', 'atlassian.com', 'ybansal@atlassian.com'], ['Dilip', 'atlassian.com', 'dreddy@atlassian.com'], ['Ruchi', 'atlassian.com', 'rmodi@atlassian.com'], ['Srinivasa', 'atlassian.com', 'seaga@atlassian.com'], ['Pooja', 'atlassian.com', 'psawant2@atlassian.com'], ['Deeksha', 'atlassian.com', 'dsood@atlassian.com'], ['Asit', 'atlassian.com', 'ajagtap@atlassian.com'], ['Srividya', 'atlassian.com', 'ssathyamurthy@atlassian.com'], ['Dhananjay', 'atlassian.com', 'dgoyani@atlassian.com'], ['Vinit', 'atlassian.com', 'vjain@atlassian.com'], ['Lokesh', 'atlassian.com', 'lsardana@atlassian.com'], ['Deepak', 'atlassian.com', 'dgupta@atlassian.com'], ['Erwan', 'atlassian.com', 'ealliaume@atlassian.com'], ['Somjit', 'atlassian.com', 'schatterjee2@atlassian.com'], ['Kuldeep', 'atlassian.com', 'kkaushik@atlassian.com'], ['Abhilasha', 'atlassian.com', 'ajain9@atlassian.com'], ['Pradeep', 'atlassian.com', 'pkaushik@atlassian.com'], ['Ramesh', 'atlassian.com', 'ranantharamaiah@atlassian.com'], ['Saraswati', 'atlassian.com', 'shegde@atlassian.com'], ['Kenny', 'atlassian.com', 'kchua@atlassian.com'], ['Amaresh', 'atlassian.com', 'adwivedi@atlassian.com'], ['Jonathan', 'atlassian.com', 'jdang2@atlassian.com'], ['Dipanjan', 'atlassian.com', 'dlaha@atlassian.com'], ['Arun', 'atlassian.com', 'aviswanathan@atlassian.com'], ['Sagar', 'atlassian.com', 'szaveri@atlassian.com'], ['Gautham', 'atlassian.com', 'gn@atlassian.com'], ['Fardin', 'atlassian.com', 'fsarker@atlassian.com'], ['Shane', 'atlassian.com', 'sfrensley@atlassian.com'], ['Luiz', 'atlassian.com', 'lpetters@atlassian.com'], ['Sami', 'atlassian.com', 'sjaatinen@atlassian.com'], ['Marzieh', 'atlassian.com', 'mmorovatpasand@atlassian.com'], ['Venky', 'atlassian.com', 'vpandian@atlassian.com'], ['Nitisha', 'atlassian.com', 'nkhandelwal@atlassian.com'], ['Prashanth', 'atlassian.com', 'pprabhu@atlassian.com'], ['Houda', 'atlassian.com', 'hchehab@atlassian.com'], ['Hady', 'atlassian.com', 'hosman@atlassian.com'], ['Katarina', 'atlassian.com', 'klukacsy@atlassian.com'], ['Suhas', 'atlassian.com', 'shariharan@atlassian.com'], ['Vijayabharathi', 'atlassian.com', 'vsenthilnathan@atlassian.com'], ['Sonia', 'atlassian.com', 'sparandekar@atlassian.com'], ['Sirisha', 'atlassian.com', 'sp@atlassian.com'], ['Itzik', 'atlassian.com', 'ifeldman@atlassian.com'], ['Durgesh', 'atlassian.com', 'dpriyaranjan@atlassian.com'], ['Sangeeta', 'atlassian.com', 'sjoglekar@atlassian.com'], ['Ekta', 'atlassian.com', 'esengar@atlassian.com'], ['Kriti', 'atlassian.com', 'ksingh@atlassian.com'], ['Ian', 'atlassian.com', 'imouton@atlassian.com'], ['Harsha', 'atlassian.com', 'hshekar@atlassian.com'], ['Mayank', 'atlassian.com', 'msawhney@atlassian.com'], ['Orhun', 'atlassian.com', 'odalabasmaz@atlassian.com'], ['Kunal', 'atlassian.com', 'kjha@atlassian.com'], ['Brian', 'atlassian.com', 'bchen2@atlassian.com'], ['Hemanshu', 'atlassian.com', 'hbhojak@atlassian.com'], ['Deepak', 'atlassian.com', 'dparthasarathy@atlassian.com'], ['Taha', 'atlassian.com', 'tkirca@atlassian.com'], ['Sagar', 'atlassian.com', 'sdeshmukh2@atlassian.com'], ['Sai', 'atlassian.com', 'spasumarthi@atlassian.com'], ['Rajesh', 'atlassian.com', 'rjha@atlassian.com'], ['Aditi', 'atlassian.com', 'asachdev@atlassian.com'], ['Vikram', 'atlassian.com', 'vjere@atlassian.com'], ['Gerard', 'atlassian.com', 'gmillar@atlassian.com'], ['Ravi', 'atlassian.com', 'rreddy@atlassian.com'], ['Yash', 'atlassian.com', 'ysharma@atlassian.com'], ['Zafer', 'atlassian.com', 'zgenckaya@atlassian.com'], ['Rohith', 'atlassian.com', 'rmakam@atlassian.com'], ['Govinda', 'atlassian.com', 'gsambamurthy@atlassian.com'], ['Vivek', 'atlassian.com', 'vkulthe@atlassian.com'], ['Ronak', 'atlassian.com', 'rjain8@atlassian.com'], ['Gaurav', 'atlassian.com', 'gawadhwal@atlassian.com'], ['Kaushik', 'atlassian.com', 'kmitra@atlassian.com'], ['Radhika', 'atlassian.com', 'rpatodiya@atlassian.com'], ['Kavita', 'atlassian.com', 'kchakravarthy@atlassian.com'], ['Raoul', 'atlassian.com', 'rdcunha@atlassian.com'], ['Vipin', 'atlassian.com', 'vgopinath@atlassian.com'], ['Amrutha', 'atlassian.com', 'aharish@atlassian.com'], ['Elaine', 'atlassian.com', 'emurray@atlassian.com'], ['Sandeep', 'atlassian.com', 'schakraborty@atlassian.com'], ['Manik', 'atlassian.com', 'mmittal@atlassian.com'], ['Vinitha', 'atlassian.com', 'vraja@atlassian.com'], ['Manrit', 'atlassian.com', 'mwalia@atlassian.com'], ['Grusha', 'atlassian.com', 'gbhalla@atlassian.com'], ['Milin', 'atlassian.com', 'mkapoor@atlassian.com'], ['Aman', 'atlassian.com', 'aking@atlassian.com'], ['Victor', 'atlassian.com', 'vphung@atlassian.com'], ['Sekhar', 'atlassian.com', 'smohanty2@atlassian.com'], ['Sourav', 'atlassian.com', 'sshaw2@atlassian.com'], ['Pawan', 'atlassian.com', 'pmehta@atlassian.com'], ['Nitesh', 'atlassian.com', 'ngupta5@atlassian.com'], ['Rajesh', 'atlassian.com', 'sr@atlassian.com'], ['Deepesh', 'atlassian.com', 'dgoel@atlassian.com'], ['Ben', 'atlassian.com', 'ben.barclay@atlassian.com'], ['Pooja', 'atlassian.com', 'proy@atlassian.com'], ['Nguyen', 'atlassian.com', 'ndang@atlassian.com'], ['Aniket', 'atlassian.com', 'abhosale@atlassian.com'], ['Fernando', 'atlassian.com', 'fbordallo@atlassian.com'], ['Dmytro', 'atlassian.com', 'dborshchov@atlassian.com'], ['Andrea', 'atlassian.com', 'aolrich@atlassian.com'], ['Apoorva', 'atlassian.com', 'aarora@atlassian.com'], ['Marcin', 'atlassian.com', 'moles@atlassian.com'], ['Lukasz', 'atlassian.com', 'lhalicki@atlassian.com'], ['Siddharth', 'atlassian.com', 'smalkireddy@atlassian.com'], ['Gaurav', 'atlassian.com', 'granade@atlassian.com'], ['Hariram', 'atlassian.com', 'hbalasundaram@atlassian.com'], ['Ashish', 'atlassian.com', 'ashirode@atlassian.com'], ['Rafael', 'atlassian.com', 'rcardoso@atlassian.com'], ['Samyak', 'atlassian.com', 'ssahu@atlassian.com'], ['Joshua', 'atlassian.com', 'jcarolan@atlassian.com'], ['Samyak', 'atlassian.com', 'ssingh2@atlassian.com'], ['Adam', 'atlassian.com', 'apetrovic@atlassian.com'], ['Peter', 'atlassian.com', 'pobara@atlassian.com'], ['Vijay', 'atlassian.com', 'vsutrave@atlassian.com'], ['Karandeep', 'atlassian.com', 'kchawla@atlassian.com'], ['Vitaly', 'atlassian.com', 'vmuhin@atlassian.com'], ['Hao', 'atlassian.com', 'hqian@atlassian.com'], ['Tanvi', 'atlassian.com', 'tchitnis@atlassian.com'], ['Byron', 'atlassian.com', 'bwalker@atlassian.com'], ['Fernanda', 'atlassian.com', 'fgomes@atlassian.com'], ['Sumit', 'atlassian.com', 'spannalall@atlassian.com'], ['Dhanraj', 'atlassian.com', 'djadhav@atlassian.com'], ['Adithya', 'atlassian.com', 'aramesh@atlassian.com'], ['Nick', 'atlassian.com', 'nschaden@atlassian.com'], ['William', 'atlassian.com', 'wpaoli@atlassian.com'], ['Daniel', 'atlassian.com', 'dsinnott@atlassian.com'], ['Dustin', 'atlassian.com', 'dmartin@atlassian.com'], ['Kamil', 'atlassian.com', 'krichert@atlassian.com'], ['Richa', 'atlassian.com', 'ragrawal@atlassian.com'], ['Jason', 'atlassian.com', 'jhorsley@atlassian.com'], ['Nicolas', 'atlassian.com', 'ndomeniconi@atlassian.com'], ['Kamil', 'atlassian.com', 'kkolonko@atlassian.com'], ['Nikhil', 'atlassian.com', 'nraman@atlassian.com'], ['Abhishek', 'atlassian.com', 'asharma@atlassian.com'], ['Gregory', 'atlassian.com', 'gwehmeier@atlassian.com'], ['Ashwin', 'atlassian.com', 'asrinivasan@atlassian.com'], ['Leonid', 'atlassian.com', 'lvysochyn@atlassian.com'], ['Roland', 'atlassian.com', 'rflanagan@atlassian.com'], ['Michael', 'atlassian.com', 'mtruong@atlassian.com'], ['Geoffrey', 'atlassian.com', 'gmoir@atlassian.com'], ['Veylen', 'atlassian.com', 'vkownden@atlassian.com'], ['Lachlan', 'atlassian.com', 'ldally@atlassian.com'], ['Manpreet', 'atlassian.com', 'msingh@atlassian.com'], ['Nikhil', 'atlassian.com', 'nlahoti@atlassian.com'], ['Puja', 'atlassian.com', 'pkajaria@atlassian.com'], ['Arthy', 'atlassian.com', 'avijayaraghavan@atlassian.com'], ['Thiago', 'atlassian.com', 'tbomfim@atlassian.com'], ['Virag', 'atlassian.com', 'vjain@atlassian.com'], ['Grant', 'atlassian.com', 'gtibbey@atlassian.com'], ['Krystian', 'atlassian.com', 'kbrazulewicz@atlassian.com'], ['Kamil', 'atlassian.com', 'kkaczmarczyk@atlassian.com'], ['Neha', 'atlassian.com', 'nkalekar@atlassian.com'], ['Benjamin', 'atlassian.com', 'bmorgan@atlassian.com'], ['Rosyll', 'atlassian.com', 'rxavier@atlassian.com'], ['Hedieh', 'atlassian.com', 'hjamshidian@atlassian.com'], ['Beata', 'atlassian.com', 'bszturemska@atlassian.com'], ['Arthur', 'atlassian.com', 'ascheeren@atlassian.com'], ['Sean', 'atlassian.com', 'syao@atlassian.com'], ['Luke', 'atlassian.com', 'lesther@atlassian.com'], ['Edouard', 'atlassian.com', 'edouard.kaiser@atlassian.com'], ['James', 'atlassian.com', 'jwinters@atlassian.com'], ['Dmitrii', 'atlassian.com', 'dsorin@atlassian.com'], ['Corne', 'atlassian.com', 'calant@atlassian.com'], ['Shane', 'atlassian.com', 'swolf@atlassian.com'], ['Tushar', 'atlassian.com', 'tmahule@atlassian.com'], ['Agustin', 'atlassian.com', 'amarseillan@atlassian.com'], ['Stephen', 'atlassian.com', 'sbennett@atlassian.com'], ['Don', 'atlassian.com', 'dfuller@atlassian.com'], ['Prashant', 'atlassian.com', 'pgadagi@atlassian.com'], ['Jagatheesh', 'atlassian.com', 'jramakrishnan@atlassian.com'], ['Andi', 'atlassian.com', 'atjong@atlassian.com'], ['Emma', 'atlassian.com', 'eysebaert@atlassian.com'], ['John', 'atlassian.com', 'jcavana@atlassian.com'], ['David', 'atlassian.com', 'drizzuto@atlassian.com'], ['Katrina', 'atlassian.com', 'klyfonseca@atlassian.com'], ['Sara', 'atlassian.com', 'shekmat@atlassian.com'], ['Djani', 'atlassian.com', 'dderviskadic@atlassian.com'], ['Renat', 'atlassian.com', 'rsabitov@atlassian.com'], ['Balazs', 'atlassian.com', 'bnagy@atlassian.com'], ['Sameh', 'atlassian.com', 'saboelnil@atlassian.com'], ['Erez', 'atlassian.com', 'erazin@atlassian.com'], ['Lavanya', 'atlassian.com', 'ltejasvani@atlassian.com'], ['Venkatram', 'atlassian.com', 'vramanathan@atlassian.com'], ['Niraj', 'atlassian.com', 'nbhawnani@atlassian.com'], ['Jay', 'atlassian.com', 'jsethi@atlassian.com'], ['David', 'atlassian.com', 'dpiper@atlassian.com'], ['David', 'atlassian.com', 'david.m@atlassian.com'], ['Deeksha', 'atlassian.com', 'drustagi@atlassian.com'], ['Dariusz', 'atlassian.com', 'dstefanski@atlassian.com'], ['Ky', 'atlassian.com', 'kypham@atlassian.com'], ['Guillermo', 'atlassian.com', 'gvieiro@atlassian.com'], ['Peter', 'atlassian.com', 'pschoeffman@atlassian.com'], ['Susana', 'atlassian.com', 'sguio@atlassian.com'], ['Josh', 'atlassian.com', 'jellis@atlassian.com'], ['Sam', 'atlassian.com', 'stardif@atlassian.com'], ['Wing', 'atlassian.com', 'wng@atlassian.com'], ['Elad', 'atlassian.com', 'eshultz@atlassian.com'], ['Henning', 'atlassian.com', 'hotto@atlassian.com'], ['Varad', 'atlassian.com', 'vpingale@atlassian.com'], ['Seema', 'atlassian.com', 'joshi.seema@atlassian.com'], ['Matthew', 'atlassian.com', 'mwarneke@atlassian.com'], ['Jesse', 'atlassian.com', 'jsmit@atlassian.com'], ['Swetha', 'atlassian.com', 'stammareddy@atlassian.com'], ['Tony', 'atlassian.com', 'tknopp@atlassian.com'], ['Jakub', 'atlassian.com', 'jmisterka@atlassian.com'], ['Preeti', 'atlassian.com', 'pkota@atlassian.com'], ['Tomasz', 'atlassian.com', 'tfranckiewicz@atlassian.com'], ['Justin', 'atlassian.com', 'jwyne@atlassian.com'], ['Pavan', 'atlassian.com', 'ppunaroor@atlassian.com'], ['Gaurang', 'atlassian.com', 'gkher@atlassian.com'], ['Nader', 'atlassian.com', 'nayyad@atlassian.com'], ['Dinesh', 'atlassian.com', 'dajmera@atlassian.com'], ['Stacey', 'atlassian.com', 'sdouglas@atlassian.com'], ['Ben', 'atlassian.com', 'bdolmar@atlassian.com']]
print(data)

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
    driver.implicitly_wait(15)  # Increase or decrease the wait time as needed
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