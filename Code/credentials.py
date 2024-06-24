from messages import bodymessage

#no. of pages to explore
start_page=1
limit=5
#company mail
companymail= "oracle.com"

schedule= False
position= 'HR'
company = 'Oracle'
# time= "Monday" 
time= "Morning" #Morning
jobID = [' for the Job - ','1625287 and 1630563',False] #if set to False dont add, True add
subject ,body = bodymessage(company=company)
# connection_message= "Hi,\nI hope this message finds you well. I'm Harsh Kashyap, and I'm an SDE Intern at Apple. I would love to connect with you and learn more about your experience. I'm also looking for opportunities to work in a great organisation like "+company+" in the future."
connection_message= "Hi,\nI hope this message finds you well.\nI'm Harsh, and I'm a Computer Science graduate from Thapar Institute . I'm reaching out to you because I'm interested in connecting with you on LinkedIn. I'm amazed with your experience in this industry.I'm always looking for ways to learn and grow, and I think that connecting with you would be a great way to do that. I'm also interested in learning more about your work and your experiences.\nThank you for your time "
# Set the path to your chromedriver executable
# chromedriver_path = '/Users/Harsh/Desktop/LinkedIn/chromedriver-mac-x64'
chromedriver_path='/Users/Harsh/Downloads/chromedriver117/chromedriver'
# Initialize the Chrome driver
chrome_profile_path = '/Users/harshkashyap/Library/Application Support/Google/Chrome/Profile 1'
profile='--profile-directory=Profile 1'




















apollo_email = 'abcd@gmail.com'
apollo_password = '1233'

# Set your LinkedIn login credentials
linkedin_email = 'abcd@gmail.com'
linkedin_password = '1233'

email = 'abcd@gmail.com'
password = '1233'
