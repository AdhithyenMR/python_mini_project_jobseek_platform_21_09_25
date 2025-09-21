# mini project in python a small job seeking platform

#---------------------------------------------------------------------------------
#=============================the class part======================================
#---------------------------------------------------------------------------------

class Job_seeks:


    # a method for chosing login and registration
    def login_or_register(self):

        is_choice = True

        while(is_choice == True):

            choice = input("\nLogin or register:")

            if choice.lower() == "login":

                return "login" 
            
            elif choice.lower() == "register":

                return "register"
            
            else:

                is_choice = True

                print("Invalid choice !!! enter either 'register' or 'login' ")
    # --------login or registratio function ends-------------

    
    #---------account creation password validation ---------------

    def account_create_usrname_pswd(self,pswd_filename_txt:str):

        is_username  = True

        while(is_username == True):# while loop for username availability check

            is_space_username = True

            while(is_space_username==True):#while loop for  username vaildation

                user_name = input("\nEnter your username: ")

                if " " in user_name:

                    print("\n\n☠️ !! Invalid username format in can't have space between !! ☠️")

                    is_space_username == True

                else:

                    print("\nvalid format")

                    break

            is_username_available_file = open(pswd_filename_txt,"r")

            is_username_avail_file_read = is_username_available_file.read()

            # to check wether the user name is available
            if user_name not in is_username_avail_file_read:

                print("\nUser name available")

                password = input("\nEnter your password: ")

                is_password_same = True

                confirm_password = ""

                while(is_password_same == True):

                    confirm_password = input("\nConfirm password:")

                    if confirm_password == password:

                        add_username_pwd_file = open(pswd_filename_txt,"a")

                        add_username_pwd_file.write(f"{user_name}      {password}\n")
                        
                        print("\n\n------Account created successfully------")

                        create_user_file = open(f"{user_name}.txt","w")

                        create_user_file.write("")

                        create_user_file.close()

                        break

                    else:

                        print("\nPassword dose'nt match try again !! 🤦")

                        is_password_same == True

                break

            else:

                print("\n\nSorry username currently not available ☹️")

                is_username = True
    #-----------account creation password validation ends-----------



    #-------------------------Login process--------------------------

    def user_login(self,passwordfile_name:str):

        is_username_false = True

        login_verification_file = open(passwordfile_name,"r")

        user_login_contents = (login_verification_file.read()).split()

        self.login_content = user_login_contents

        print(user_login_contents)

        while(is_username_false==True): # while loop for user name verification

            username = input("\nEnter your user name: ")

            if (username in user_login_contents) and (user_login_contents.index(username) == 0 or user_login_contents.index(username) % 2 == 0) :


                print("\nUser name verified")

                is_password_false = True

                count = 0

                while(is_password_false == True and count < 3):# while loop for password verification

                    username_index = user_login_contents.index(username)

                    password = input("\nEnter your password: ")

                    # if password matches
                    if (password in user_login_contents) and (user_login_contents.index(password) % 2 != 0) and (user_login_contents.index(password) == (username_index + 1)):

                        print(f"\n Welcome {username} ")

                        self.username = username

                        self.password = password

                        return "login_success" , username

                        break

                    else :

                        count += 1

                        print(F"\nInvalid password !! {3 - count} tries remaining")

                        is_password_false == True

                break

            else:

                print("\ninvalid user name") 

                is_username_false = True



    #---------------------login process ends-------------------------




    #----------------------Username and password updation-------------

   


    # ---------------------username and passwor section ends


 #==========================the class part ends===================================

        


#******************************************************************************
#******************************************************************************




#--------------------------------------------------------------------------------------
#=========================the main section starts======================================
#--------------------------------------------------------------------------------------


print("\n\n---------Welcome to job seek----------\n\n")




is_who_r_u = True

who_r_u = ""

while(is_who_r_u == True):




    # Who are you (To ask the user if he is a jobseeker or customer)


    who_r_u = input("\n\nWho are you [Jobseeker or Company or Exit]: \n")



    # When choice is Job Seeker

    #===============job seeker section starts=======================
    if who_r_u.lower() == "jobseeker":

        job_seeker_logOrreg = Job_seeks()

        jobseeker_choice_logoreg = job_seeker_logOrreg.login_or_register()
        

        # ---------------when the jobseeker chose to register--------------
        if jobseeker_choice_logoreg == "register":

            print("\n\n------Welcome to  job seeker registration page------- ")

            jobseeker_acc_creation = Job_seeks()

            jobseeker_acc_creation.account_create_usrname_pswd("jobseeker_username_pswd.txt")

        #-----------jobseeker registration ends------------------



        # --------------------if jobseeker chose login----------------
        else:

            print("\n\n-----Welcome to job seeker login page------")

            jobseeker_login = Job_seeks()

            login_status,user_name = jobseeker_login.user_login("jobseeker_username_pswd.txt")

            # if login process was success
            if login_status == "login_success":

                is_jobseekers_choice  = True

                while(is_jobseekers_choice == True):

                    print("\n\n💼 Jobs \n😴 Logout")

                    what_to_do = input("\nEnter your choice from above: ")


                    # ---------------------update profile section starts---------------------
                    

                    #--------------------update profile section ends -------------------------





                    #--------------------jobs section starts----------------------------------
                    if what_to_do.lower() == "jobs":

                        print("\nWelcome to jobs:")

                        print("\n\n-----Companies rady to hire you------")

                        display_company_open = open("company_password.txt","r")

                        comapny_names = (display_company_open.read()).split()

                        for i in comapny_names:

                            if comapny_names.index(i) == 0 or comapny_names.index(i) % 2 == 0:

                                print(f"\n{i}")

                        is_company_name = True

                        while(is_company_name):

                            company = input("\nSelect company : ")
                            print("\n\n")

                            

                            if company in comapny_names:

                                print("------Available vacancies------\n\n")

                                vacancies = {}

                                with open("Wipro.txt", "r") as contents:
                                    for line in contents:
                                        if line.strip():  
                                            job, reqs = line.strip().split(":", 1)   
                                            job = job.strip()
                                            reqs = reqs.strip()
                                            vacancies[job] = eval(reqs) 

                                for i in vacancies:

                                    print(i)

                                is_vacancy_choice = True

                                while(is_vacancy_choice == True):

                                    vacancy_choice = input("\nSelect Vacancy: ")

                                    print("\n\nRequirements for the job:-\n")

                                    for i in vacancies[vacancy_choice]:

                                        print(i,":",vacancies[vacancy_choice].get(i))

                                    if vacancy_choice in vacancies:

                                        eligible = input("\nDo you want to check wether you are eligible [yes/no]: ")

                                        if eligible.lower() == "yes":

                                            user_eligiblity = {}

                                            for i in vacancies[vacancy_choice]:

                                                print(i,end=" ")

                                                user_eligiblity[i] = input(": ")

                                            if user_eligiblity == vacancies[vacancy_choice]:

                                                print("\n You are Eligilble for this role ....")

                                            else: 

                                                print("\nYou are not eligible")

                                            
                                        break
                                
                                    else:

                                        print("\nVacacncy not available or found !! Select one from the given !!!!")


                                break


                            else:

                                print("\nCompany not available Select one from the options")




                    #--------------------jobs section ends------------------------------------





                    #---------------------logout section-----------------------------------
                    elif what_to_do.lower() == "logout":

                        print("\nGoodbye for now ! stay motivated")

                        break

                    #---------------------logout section ends-----------------------------


                    #--------------------if he chose anything other ---------------------
                    else:

                        print("\nInvalid choice try again !!")

                        is_jobseekers_choice = True
                    
                    #-------------------if he chose anything other ends-------------------
        
        
        
        # ---------------------------jobseeker logouts--------------------




        
    #--------------jobseeker section ends-------------------




    #*********************************************************





    # when choice is company

    #================company section stats==================
    elif who_r_u.lower() == "company":


        print("\nHi  Company")

        company_logOreg = Job_seeks()

        company_choice_reg_log = company_logOreg.login_or_register()#call login registration function



        #- --------------------if the company chose register------------------- 
        if company_choice_reg_log == "register":

            print("\n\n----Welcome to registration page----")

            company_registration = Job_seeks()

            company_registration.account_create_usrname_pswd("company_password.txt")


        #--------------------company registration section ends---------------------------




        #--------------------if he chose login---------------------------------

        else:

            print("\n\n-----Welcome to  company login page-------")

            company_login = Job_seeks()

            login_status,user_name = company_login.user_login("company_password.txt")

            if login_status == "login_success":

                is_companys_choice = True

                # to ask what company wants to do
                while(is_companys_choice == True):

                    print("\n\n💼Add Vacancy  \nLogout")

                    what_to_do = input("Enter your choice from above: ")



                    #------------------Update profile section starts------------------
                    

                    #----------------Update profile section end-----------------------




                    #-------------Add Vacancy section starts-------------------------
                    if what_to_do.lower() == "add vacancy":


                        print("\nWelcome to add vacancy page")

                        vaccancy_name = input("\nEnter your vacancy / position name: ")

                        is_add_requirements = True

                        requiremetns = {}

                        while(is_add_requirements == True):

                            req = input("\nEnter your qualification for this job: ")

                            requiremetns[req] = input("Enter the required: ")

                            continue_req = input("\nType yes to continue adding requirements or no to stop: ")

                            if continue_req.lower() == "no":

                                break

                        add_vacancy_details = open(f"{user_name}.txt","a")

                        add_vacancy_details.write(f"\n{vaccancy_name} : {requiremetns}")

                        add_vacancy_details.close()

                        print("\n----Requirements added successfully----")

                        


                    #-------------Add vacancy section ends---------------------------



                    #---------------View request section Starts---------------------
                    

                    #----------------view request section ends-----------------------


                    #---------------Logout section ----------------------------------
                    elif what_to_do.lower() == "logout":

                            print("\nGoodbye for now !! lets make this big")

                            break

                    #---------------------logout section ends----------------------



                    #-------------------if he chose anything else----------------
                    else:

                        print("\nInvalid choice Try again !!!")

                        is_companys_choice = True

                    #------------------if he chose anyhting else ends------------


        #----------------------company logout----------------------------------

    #------------company section ends--------------





    #***********************************************






    # ----------------if the user wants to exit----------------------
    elif who_r_u.lower() == "exit":

        print("\n\n-------------Thank you and visit again-----------------")

        break

    #-----------------------user exit section starts-------------------


    


    #**************************************************************************





    # when he chose something else other than company and jobseeker


    else:

        print("\nInvalid Choice !!!!  Try again !!!")

        is_who_r_u = True 


#--------------------------------------------------------------------------------------
#==============================main section ends=======================================
#--------------------------------------------------------------------------------------