# processing the data. Abstracted part
import os 
import credentials as cr
def tablebuilder(string, companymail):
# Split the string by commas
    entries = string.split(',')
    # Initialize the 2D list
    table = [["FirstName", "Company", "Email"]]

    # Iterate over the entries and extract the relevant information
    for entry in entries:
        try:
            # Split the entry into FirstName, LastName, and Email
            name_email = entry.split('<')
            if name_email[0].strip() == "(No Name)":
                first_name= " "
            else :
                name_parts = name_email[0].split()
                first_name = name_parts[0]
                if(len(first_name)<=1):
                    first_name=" "
            email = name_email[1].replace('>', "")
            # Determine the Company based on the email domain
            if email == "No Email":
                continue
            else:
                company = email.split('@')[1]
                if company.strip() != companymail:
                    continue

            # Add the information to the 2D list
            table.append([first_name.strip(), company.strip(), email.strip()])
        except Exception:
            print(" ")

    return table

def runmailer():
    text='''Unsuccesful Email for Venky -> vpandian@atlassian.com
Unsuccesful Email for Nitisha -> nkhandelwal@atlassian.com
Unsuccesful Email for Prashanth -> pprabhu@atlassian.com
Unsuccesful Email for Houda -> hchehab@atlassian.com
Unsuccesful Email for Hady -> hosman@atlassian.com
Unsuccesful Email for Katarina -> klukacsy@atlassian.com
Unsuccesful Email for Suhas -> shariharan@atlassian.com
Unsuccesful Email for Vijayabharathi -> vsenthilnathan@atlassian.com
Unsuccesful Email for Sonia -> sparandekar@atlassian.com
Unsuccesful Email for Sirisha -> sp@atlassian.com
Unsuccesful Email for Itzik -> ifeldman@atlassian.com
Unsuccesful Email for Durgesh -> dpriyaranjan@atlassian.com
Unsuccesful Email for Sangeeta -> sjoglekar@atlassian.com
Unsuccesful Email for Ekta -> esengar@atlassian.com
Unsuccesful Email for Kriti -> ksingh@atlassian.com
Unsuccesful Email for Ian -> imouton@atlassian.com
Unsuccesful Email for Harsha -> hshekar@atlassian.com
Unsuccesful Email for Mayank -> msawhney@atlassian.com
Unsuccesful Email for Orhun -> odalabasmaz@atlassian.com
Unsuccesful Email for Kunal -> kjha@atlassian.com
Unsuccesful Email for Brian -> bchen2@atlassian.com
Unsuccesful Email for Hemanshu -> hbhojak@atlassian.com
Unsuccesful Email for Deepak -> dparthasarathy@atlassian.com
Unsuccesful Email for Taha -> tkirca@atlassian.com
Unsuccesful Email for Sagar -> sdeshmukh2@atlassian.com
Unsuccesful Email for Sai -> spasumarthi@atlassian.com
Unsuccesful Email for Rajesh -> rjha@atlassian.com
Unsuccesful Email for Aditi -> asachdev@atlassian.com
Unsuccesful Email for Vikram -> vjere@atlassian.com
Unsuccesful Email for Gerard -> gmillar@atlassian.com
Unsuccesful Email for Ravi -> rreddy@atlassian.com
Unsuccesful Email for Yash -> ysharma@atlassian.com
Unsuccesful Email for Zafer -> zgenckaya@atlassian.com
Unsuccesful Email for Rohith -> rmakam@atlassian.com
Unsuccesful Email for Govinda -> gsambamurthy@atlassian.com
Unsuccesful Email for Vivek -> vkulthe@atlassian.com
Unsuccesful Email for Ronak -> rjain8@atlassian.com
Unsuccesful Email for Gaurav -> gawadhwal@atlassian.com
Unsuccesful Email for Kaushik -> kmitra@atlassian.com
Unsuccesful Email for Radhika -> rpatodiya@atlassian.com
Unsuccesful Email for Kavita -> kchakravarthy@atlassian.com
Unsuccesful Email for Raoul -> rdcunha@atlassian.com
Unsuccesful Email for Vipin -> vgopinath@atlassian.com
Unsuccesful Email for Amrutha -> aharish@atlassian.com
Unsuccesful Email for Elaine -> emurray@atlassian.com
Unsuccesful Email for Sandeep -> schakraborty@atlassian.com
Unsuccesful Email for Manik -> mmittal@atlassian.com
Unsuccesful Email for Vinitha -> vraja@atlassian.com
Unsuccesful Email for Manrit -> mwalia@atlassian.com
Unsuccesful Email for Grusha -> gbhalla@atlassian.com
Unsuccesful Email for Milin -> mkapoor@atlassian.com
Unsuccesful Email for Aman -> aking@atlassian.com
Unsuccesful Email for Victor -> vphung@atlassian.com
Unsuccesful Email for Sekhar -> smohanty2@atlassian.com
Unsuccesful Email for Sourav -> sshaw2@atlassian.com
Unsuccesful Email for Pawan -> pmehta@atlassian.com
Unsuccesful Email for Nitesh -> ngupta5@atlassian.com
Unsuccesful Email for Rajesh -> sr@atlassian.com
Unsuccesful Email for Deepesh -> dgoel@atlassian.com
Unsuccesful Email for Ben -> ben.barclay@atlassian.com
Unsuccesful Email for Pooja -> proy@atlassian.com
Unsuccesful Email for Nguyen -> ndang@atlassian.com
Unsuccesful Email for Aniket -> abhosale@atlassian.com
Unsuccesful Email for Fernando -> fbordallo@atlassian.com
Unsuccesful Email for Dmytro -> dborshchov@atlassian.com
Unsuccesful Email for Andrea -> aolrich@atlassian.com
Unsuccesful Email for Apoorva -> aarora@atlassian.com
Unsuccesful Email for Marcin -> moles@atlassian.com
Unsuccesful Email for Lukasz -> lhalicki@atlassian.com
Unsuccesful Email for Siddharth -> smalkireddy@atlassian.com
Unsuccesful Email for Gaurav -> granade@atlassian.com
Unsuccesful Email for Hariram -> hbalasundaram@atlassian.com
Unsuccesful Email for Ashish -> ashirode@atlassian.com
Unsuccesful Email for Rafael -> rcardoso@atlassian.com
Unsuccesful Email for Samyak -> ssahu@atlassian.com
Unsuccesful Email for Joshua -> jcarolan@atlassian.com
Unsuccesful Email for Samyak -> ssingh2@atlassian.com
Unsuccesful Email for Adam -> apetrovic@atlassian.com
Unsuccesful Email for Peter -> pobara@atlassian.com
Unsuccesful Email for Vijay -> vsutrave@atlassian.com
Unsuccesful Email for Karandeep -> kchawla@atlassian.com
Unsuccesful Email for Vitaly -> vmuhin@atlassian.com
Unsuccesful Email for Hao -> hqian@atlassian.com
Unsuccesful Email for Tanvi -> tchitnis@atlassian.com
Unsuccesful Email for Byron -> bwalker@atlassian.com
Unsuccesful Email for Fernanda -> fgomes@atlassian.com
Unsuccesful Email for Sumit -> spannalall@atlassian.com
Unsuccesful Email for Dhanraj -> djadhav@atlassian.com
Unsuccesful Email for Adithya -> aramesh@atlassian.com
Unsuccesful Email for Nick -> nschaden@atlassian.com
Unsuccesful Email for William -> wpaoli@atlassian.com
Unsuccesful Email for Daniel -> dsinnott@atlassian.com
Unsuccesful Email for Dustin -> dmartin@atlassian.com
Unsuccesful Email for Kamil -> krichert@atlassian.com
Unsuccesful Email for Richa -> ragrawal@atlassian.com
Unsuccesful Email for Jason -> jhorsley@atlassian.com
Unsuccesful Email for Nicolas -> ndomeniconi@atlassian.com
Unsuccesful Email for Kamil -> kkolonko@atlassian.com
Unsuccesful Email for Nikhil -> nraman@atlassian.com
Unsuccesful Email for Abhishek -> asharma@atlassian.com
Unsuccesful Email for Gregory -> gwehmeier@atlassian.com
Unsuccesful Email for Ashwin -> asrinivasan@atlassian.com
Unsuccesful Email for Leonid -> lvysochyn@atlassian.com
Unsuccesful Email for Roland -> rflanagan@atlassian.com
Unsuccesful Email for Michael -> mtruong@atlassian.com
Unsuccesful Email for Geoffrey -> gmoir@atlassian.com
Unsuccesful Email for Veylen -> vkownden@atlassian.com
Unsuccesful Email for Lachlan -> ldally@atlassian.com
Unsuccesful Email for Manpreet -> msingh@atlassian.com
Unsuccesful Email for Nikhil -> nlahoti@atlassian.com
Unsuccesful Email for Puja -> pkajaria@atlassian.com
Unsuccesful Email for Arthy -> avijayaraghavan@atlassian.com
Unsuccesful Email for Thiago -> tbomfim@atlassian.com
Unsuccesful Email for Virag -> vjain@atlassian.com
Unsuccesful Email for Grant -> gtibbey@atlassian.com
Unsuccesful Email for Krystian -> kbrazulewicz@atlassian.com
Unsuccesful Email for Kamil -> kkaczmarczyk@atlassian.com
Unsuccesful Email for Neha -> nkalekar@atlassian.com
Unsuccesful Email for Benjamin -> bmorgan@atlassian.com
Unsuccesful Email for Rosyll -> rxavier@atlassian.com
Unsuccesful Email for Hedieh -> hjamshidian@atlassian.com
Unsuccesful Email for Beata -> bszturemska@atlassian.com
Unsuccesful Email for Arthur -> ascheeren@atlassian.com
Unsuccesful Email for Sean -> syao@atlassian.com
Unsuccesful Email for Luke -> lesther@atlassian.com
Unsuccesful Email for Edouard -> edouard.kaiser@atlassian.com
Unsuccesful Email for James -> jwinters@atlassian.com
Unsuccesful Email for Dmitrii -> dsorin@atlassian.com
Unsuccesful Email for Corne -> calant@atlassian.com
Unsuccesful Email for Shane -> swolf@atlassian.com
Unsuccesful Email for Tushar -> tmahule@atlassian.com
Unsuccesful Email for Agustin -> amarseillan@atlassian.com
Unsuccesful Email for Stephen -> sbennett@atlassian.com
Unsuccesful Email for Don -> dfuller@atlassian.com
Unsuccesful Email for Prashant -> pgadagi@atlassian.com
Unsuccesful Email for Jagatheesh -> jramakrishnan@atlassian.com
Unsuccesful Email for Andi -> atjong@atlassian.com
Unsuccesful Email for Emma -> eysebaert@atlassian.com
Unsuccesful Email for John -> jcavana@atlassian.com
Unsuccesful Email for David -> drizzuto@atlassian.com
Unsuccesful Email for Katrina -> klyfonseca@atlassian.com
Unsuccesful Email for Sara -> shekmat@atlassian.com
Unsuccesful Email for Djani -> dderviskadic@atlassian.com
Unsuccesful Email for Renat -> rsabitov@atlassian.com
Unsuccesful Email for Balazs -> bnagy@atlassian.com
Unsuccesful Email for Sameh -> saboelnil@atlassian.com
Unsuccesful Email for Erez -> erazin@atlassian.com
Unsuccesful Email for Lavanya -> ltejasvani@atlassian.com
Unsuccesful Email for Venkatram -> vramanathan@atlassian.com
Unsuccesful Email for Niraj -> nbhawnani@atlassian.com
Unsuccesful Email for Jay -> jsethi@atlassian.com
Unsuccesful Email for David -> dpiper@atlassian.com
Unsuccesful Email for David -> david.m@atlassian.com
Unsuccesful Email for Deeksha -> drustagi@atlassian.com
Unsuccesful Email for Dariusz -> dstefanski@atlassian.com
Unsuccesful Email for Ky -> kypham@atlassian.com
Unsuccesful Email for Guillermo -> gvieiro@atlassian.com
Unsuccesful Email for Peter -> pschoeffman@atlassian.com
Unsuccesful Email for Susana -> sguio@atlassian.com
Unsuccesful Email for Josh -> jellis@atlassian.com
Unsuccesful Email for Sam -> stardif@atlassian.com
Unsuccesful Email for Wing -> wng@atlassian.com
Unsuccesful Email for Elad -> eshultz@atlassian.com
Unsuccesful Email for Henning -> hotto@atlassian.com
Unsuccesful Email for Varad -> vpingale@atlassian.com
Unsuccesful Email for Seema -> joshi.seema@atlassian.com
Unsuccesful Email for Matthew -> mwarneke@atlassian.com
Unsuccesful Email for Jesse -> jsmit@atlassian.com
Unsuccesful Email for Swetha -> stammareddy@atlassian.com
Unsuccesful Email for Tony -> tknopp@atlassian.com
Unsuccesful Email for Jakub -> jmisterka@atlassian.com
Unsuccesful Email for Preeti -> pkota@atlassian.com
Unsuccesful Email for Tomasz -> tfranckiewicz@atlassian.com
Unsuccesful Email for Justin -> jwyne@atlassian.com
Unsuccesful Email for Pavan -> ppunaroor@atlassian.com
Unsuccesful Email for Gaurang -> gkher@atlassian.com
Unsuccesful Email for Nader -> nayyad@atlassian.com
Unsuccesful Email for Dinesh -> dajmera@atlassian.com
Unsuccesful Email for Stacey -> sdouglas@atlassian.com
Unsuccesful Email for Ben -> bdolmar@atlassian.com'''

    lines = text.split('\n')  # Split the string into lines
    filtered_lines = [line for line in lines if 'Successful Email' not in line]  # Filter out lines with 'Unsuccessful Email'
    
    text = '\n'.join(filtered_lines)  # Join the filtered lines back into a string
    lines = text.split('\n')  # Split the string into lines
    email_list = [[line.split(' -> ')[0].split('Unsuccesful Email for ')[1].strip(), 
                cr.company,
                line.split(' -> ')[1].strip()] for line in lines]
    return email_list

# string =" (No Name) <tmohanasundaram@paypal.com>, Raghavender Jogaraju <No Email>, Sendhil Mohanam <smohanam@paypal.com>, Radhakrishnan Ramasamy <rramasamy@paypal.com>, Lakshmi Karthikesan <lkarthikesan@paypal.com>, Jyothi Sree <sjyothi@paypal.com>, Suryakant <No Email>, Shishir Kumar <skumar@paypal.com>, Yashmeet Singh <ysingh@paypal.com>, Shweta Arora <sarora@paypal.com>, Saravanan Madhavan <smadhavan@paypal.com>, Sachin Singh <ssingh@paypal.com>, Jayachandran Natarajan <jaynatarajan@paypal.com>, Sambit Sahoo <No Email>, Shriguru Shet <sshet@paypal.com>, Manikant Pandit <No Email>, Saisheela Rajan <sarajan@paypal.com>, Pooja Waikar <pwaikar@paypal.com>, Swamisekhar Jakkula <sjakkula@paypal.com>, Koushik Matheeswar <kmatheeswar@paypal.com>, Varun Kalaiselvan <vkalaiselvan@paypal.com>, Karthikeyan Dhasarathan <kdhasarathan@paypal.com>, Animesh Pal <No Email>, Anupam Rudranand <arudranand@paypal.com>, Varun Bhardwaj <vbhardwaj@paypal.com>, Shankari Sadasivam <ssadasivam@paypal.com>, Veeramani Vs <vvs@paypal.com>, Amjed Shareef <No Email>, Arunchunai Pugalenthi <No Email>, Amrit Kumar <amrikumar@deloitte.com>, Suman Manchikanti <No Email>, Subhrat Mahajan <No Email>, Aman Pandey <apandey@paypal.com>, Ramprasad Balaji <rambalaji@paypal.com>, Subhra <No Email>, Arvind Pandey <apandey@paypal.com>, Rakesh Nair <rnair@paypal.com>, Ashmeet Chhabra <No Email>, Sabyasachi Sengupta <ssengupta@paypal.com>, Rajesh Rajan <rrajan@paypal.com>, Rama Vadakattu <rvadakattu@paypal.com>, Irit Malka <imalka@paypal.com>, Subhadip Panja <No Email>, Shruti Dasgupta <No Email>, Rahul Vyas <No Email>, Lalit Vij <No Email>, Gowri Angusamy <gangusamy@paypal.com>, Tulasireddy Yeddula <No Email>, Monish K <mk@paypal.com>, Alexander Sebastian <asebastian@paypal.com>,"
# string =" Ha Kashyap <harsh.kashyap2001@gmail.com>, harsh <No Email>, Harsha <myselfhkashyap@gmail.com>, Haersh <hkashyap_be19@thapar.edu,"
# print(tablebuilder(string=string, companymail="gmail.com"))

def storeFile(company, position, data):
    company="Companies/"+company
    if os.path.exists(company):
        print(f"The directory '{company}' already exists.")
    else:
        # Create the directory
        os.makedirs(company)


    # Create a text file
    file_name = position+".txt"  # Replace with the desired file name
    file_path = os.path.join(company, file_name)
    if os.path.exists(file_path):

        # Open the file in append mode and write the data
        with open(file_path, 'a') as file:
            file.write(str(data))
            file.write("\n\n")
    else:
        # Write the data to the file
        with open(file_path, 'w') as file:
            file.write(str(data))
            
