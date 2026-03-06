import turtle
def add_expense():
    a = 0
    o = 0
    d = 0
    while a == 0: # i used accumulator for and ask the question again
        try: # if  a user write str,bool,list ect. catch the error
            date_year=int(input("What was the year of your expense?(between 2000-2025):"))
            while date_year not in range(2000,2026):         # for limiting the year 
                print("give a valid year please")
                date_year=int(input("What was the year of your expense?:"))
            print("1.January")
            print("2.February")
            print("3.March")
            print("4.April")
            print("5.May")
            print("6.June")
            print("7.July")
            print("8.August")
            print("9.September")
            print("10.October")
            print("11.November")
            print("12.December")
            date_month=int(input("What was your month of your expense,write your month number:"))
            while date_month not in range(1,13):      # there is 12 months
                print("give a valid month please")
                date_month=int(input("Select the month in number"))            
            date_day=int(input("What was the day of your expense?:"))
            while date_day not in range(1,32):
                print("Give a valid day please.")
                date_day=int(input("What was the day of your expense?:"))
            while o ==0:
                if date_month in [4,6,9,11] and date_day > 30:        # catch the error if day not in the specific months
                    print("Give a valid day please.")
                    date_day=int(input("What was the day the day of your expense?:"))
                elif date_month == 2 and date_year%4 == 0 and date_day>29:
                    print("Give a valid day please.")
                    date_day=int(input("What was the day of your expense?:"))
                elif date_month == 2 and date_year%4 != 0 and date_day>28:
                    print("Give a valid day please.")
                    date_day=int(input("What was the day of your expense ?:"))
                else:
                    o =1

            amount = float(input("How much did your expense cost?:"))
            while d == 0:
                if amount > 2500:
                    print("Sorry,we can't give the amount more than 2500 $ in this program")
                    amount = float(input("How much did it cost?:"))
                else:
                    d = 1

            a = 1 # if user writes correct this end the loop

        except Exception:          # control of the inputs
            print("Give a valid value please!") # the error message
    description = 0 # i prefer use like that because if i dont write it will give variable not found error probably...
    ğ = 0
    while ğ ==0:# Same as line 4
        try:
            print("\n--- Select the category---")
            print("1.Food")
            print("2.Housing")
            print("3.Transportation")
            print("4.Education")                          
            print("5.Entertainment")
            print("6.Shopping")
            print("7.Other")
            choice = int(input("select your category as number(1-7):"))
            while choice not in range(1,8):# if a person give int but not in (1,8) it will catch th
               print("Give a valid value please!")
               choice = int(input("select your category as number(1-7):"))  
            ğ = 1
        except Exception:
            print("Give a valid value please!")
            choice = int(input("select your category as number(1-7):"))

    if choice == 1:
        description = "Food"
    elif choice ==2:
        description = "Housing"
    elif choice ==3:
        description = "Transportation"
    elif choice == 4:                               # Choice of description(I can use the dictionary for short this part but when i write this part we did not learn dictionary.But i dont want to change this) 
        description = "Education"
    elif choice == 5:
        description = "Entertainment"
    elif choice == 6:
        description = "Shopping"
    elif choice == 7:
        description = "Other"

    h = 0
    while h == 0: # Same as line 4
        try:
            give_details=input("Give details for your expense:")
            h = 1
        except Exception:
            print("Give a valid value please!")


    total_detail=description+"\t"+give_details
    
    with open("expenses.txt","a") as file:  #i use append(a) beacuse there will be many expenses and if i use w it will delete the all previous ones    # i used with and for mixed in my code.Because i want to understand both of them 
        file.write(str(date_year)+"-")  # it will write date_year(i should convert this into string because text only get str) and    
        file.write(str(date_month)+"-") # it will write date_month into expenses.txt
        file.write(str(date_day)+"\t")   #  it will write date_day into expenses.txt(and \t for separate with amount and date)   
        file.write(str(amount)+"\t")      # it will write date_month into expenses.txt
        file.write(total_detail+"\n")    #  it will write total_detail into expenses.txt(if i dont use (\n) in this the next add expenses will add the previous one without tab  )
   
    print(date_year,"-",date_month,"-",date_day,"\t",amount,"\t",description,"\t",give_details)

    print("Done")


def produce_bar_chart():
    try: # if a person used this function more than twice
        wn = turtle.Screen()
        wn.setup(600,600,0,0)
        wn.bgcolor("green")
        alex = turtle.Turtle()
        alex.speed(0)
        alex.pensize(3)                # all of them for position the alex and setting the screen
        alex.penup()
        alex.forward(-100)
        alex.pendown()
        def drawBar(height,name,color):         # for bar
            alex.fillcolor(color)
            alex.begin_fill()
            alex.left(90)
            alex.forward(height)
            alex.write(str(name))   # it does not needed to convert the str because we already known what will be(categories which all of them will str) here but i want to converted just in case
            alex.right(90)
            alex.forward(40)
            alex.right(90)
            alex.forward(height)
            alex.left(90)
            alex.end_fill()

        infile = open("expenses.txt","r")        # this (100-126) to calculate all the expenses as a categories   
        Food = 0
        Housing = 0
        Transportation = 0         # i gave them variable as categories
        Education = 0             
        Entertainment = 0
        Shopping = 0
        Other = 0
        for aline in infile: # then start the loop start with first line to last line
            b = aline.split()       # slice them with split with default slice operator is tab(i hope i write correct),turn them into list,
            dataline = b[2]        # get the category of the line(it is string)
            the_amount = b[1]      # get the amount of the line (it is str)
            if dataline == "Food":
                Food = Food + float(the_amount) #i need to convert them float for adding
            elif dataline == "Housing":
                Housing = Housing + float(the_amount)
            elif dataline == "Transportation":
                Transportation = Transportation + float(the_amount)
            elif dataline == "Education":                                     #and if we use if state we can find the category of this line
                Education = Education + float(the_amount)                     # also with the variable that i assign we can add this line amount which variable it is in
            elif dataline == "Entertainment":
                Entertainment =Entertainment + float(the_amount)
            elif dataline == "Shopping":
                Shopping = Shopping+ float(the_amount)
            elif dataline == "Other":
                Other = Other + float(the_amount)                             #in the end all categories have a value diffirent than zero
        infile.close()

        drawBar(Food/10,"Food","red")
        drawBar(Housing/10,"Housing","pink")
        drawBar(Transportation/10,"Transportation","blue")
        drawBar(Education/10,"Education","brown")                    #draw the bar chart(i divide the variable because the amount can be very high so i need to block this)
        drawBar(Entertainment/10,"Entertaiment","black")
        drawBar(Shopping/10,"Shopping","yellow")
        drawBar(Other/10,"Other","orange")
        infile.close()
        wn.exitonclick()
    except turtle.Terminator:
        turtle.clearscreen()
        turtle.resetscreen()         #if the user call this function again there will be error because the turtle as defiened s
        produce_bar_chart()             #S firstly we need clear the screen(if we dont the previous bar chart is overwrite the previous one) and reset the screen after that we can call this func again


def view_expenses():
    h = 0
    while h ==0:# Same logic as line 4
        try:
            print("\n--- View_expense ---")
            print("1.Display all expenses")
            print("2.Display the expenses as category?")
            choice_view=int(input("Which type do you want to see(1-2) ?:"))
            while choice_view not in range(1,3):
                print("Give a valid value please")
                choice_view=int(input("Which type do you want to see ?:"))
            h = 1
        except Exception:
            print("Give a valid value please!")

    if choice_view == 1:   
        print("Date\t\tAmount\tCategoryDetail")      # give a better look 
    
        with open("expenses.txt","r") as f:   
            f_contents = f.read()        # i need to write in read not readlines if i do that it will write all of them with appended and in a list separate with commas
            print(f_contents)       

    elif choice_view ==2:
        print("Date","\t","\t""Amount","","Category","","Description") # give a better look
        with open("expenses.txt","r") as f: # start with loop
            lines = f.readlines()       # but this time for my code i need all of them as list
        categories = ["Food", "Housing", "Transportation", "Education", "Entertainment", "Shopping", "Other"] #i made list of categories for the for loop
        for category_name in categories: #get the list
            for line in lines:
                category = line.strip().split()    # line is list so first i should .strip() to separeate then use .split() because:
                if category[2] == category_name:    # category[2] is the category of lines
                        print(line.strip())         # if i dont use .strip() it will give list


def search_expense():
    b = 0
    while b ==0:# Same  logic as line 4
        try:
            print("\n--- Search for expenses ---")
            print("1. As year")
            print("2. As month")
            print("3. As category")
            print("4. key description")
        
            choice = int(input("How do you want to search your expense?(1-4):"))
            while choice not in range(1,5):
                print("Give a valid value please!")
                choice = int(input("How do you want to search your expense?(1-4):"))
            b = 1
        except Exception:
            print("Give a valid value please!")
    
    if choice == 1:
        year_viewer()
    elif choice == 2:
        month_viewer()
    elif choice == 3:                     # this funtion serve as menu
         category_searcher()
    elif choice == 4:
        description_searcher()


def year_viewer():     #this is extra function but i want to add
    infile = open("expenses.txt","r")
    g = 0
    find = False
    while g ==0: #same logic as 4
        try:
                choice_year = int(input("What year you want to get from your expense between 2000-2025 ?:"))
                if choice_year not in range(2000,2026):
                    print("Give a valid value please")
                else:
                    g = 1
        except Exception:
            print("Give a valid value please !")
    for aline in infile:
        b = aline.split("-") #we dont need tab for split for find year.To find the year first we need split this with "-"
        dataline = b[0]      #we splited like: ["2013","5","5  15.0    food    asd" ] and [0] is the year
        if choice_year == int(dataline):  #we should change int because in text file all of them str 
            print(aline)      #check the line if it is satisfy the condition.If it is than write the line
            find = True
    if find == False:
        print("There is no expense in year:",choice_year)       # if users input does not match any year in expense it will this error
    infile.close()


def month_viewer():    #this is extra function but i want to add
    c =0
    find = False
    infile = open("expenses.txt","r")
    while c ==0:# Same logic as line 4 and  and previous fun
        try:
            print("1.January")
            print("2.February")
            print("3.March")
            print("4.April")
            print("5.May")
            print("6.June")
            print("7.July")
            print("8.August")
            print("9.September")
            print("10.October")
            print("11.November")
            print("12.December")
            choice_month = int(input("What month do you want to see(1-12) ?:"))
            if choice_month not in range(1,13):
                    print("Give a valid value please")
            else:
                c = 1
        except Exception:
            print("Give a valid value please!")
    for aline in infile:
        b = aline.split("-")
        dataline = b[1]
        if choice_month == int(dataline):
            print(aline)
            find = True
    if find == False:
        print("Not found")
    infile.close()


def category_searcher():
    t = 0
    while t ==0: #same logic as line 4
        try:
            print("1. Food")
            print("2. Housing")
            print("3. Transpotation")
            print("4. Education")
            print("5. Entertainment")
            print("6. Shopping")
            print("7. Other")
            choice_category=int(input("What is the category that you want to see?:"))
            while choice_category not in range(1,8):
                print("Give a valid value please!")
            t = 1
        except Exception:
            print("Give a valid value please!")
    
    category_map ={1:"Food",2:"Housing",3:"Transportation",4:"Education",5:"Entertainment",6:"Shopping",7:"Other"}  #i make the choice and category in dictionary       
    chosen_category = category_map[choice_category]      #find what category the user want
    find = False                        #if the category not in expenses.txt this will keep same and will catch the error 
    with open("expenses.txt","r") as f: 
        for aline in f:                 #start reading in line with for loop
            b = aline.split()            #they are str ,so i split them to get the category value in line(but after this our line converted into list)
            dataline = b[2]               # get the category
            if dataline == chosen_category:   
                print(aline.strip())       # it is list to if dont use.strip they line will be in square brackets
                find = True      #if the category in expenses.txt,it will not let execute the next code
    if find == False:       
        print("There is no expense in category of",category_map[choice_category])       #notify the user

           

def description_searcher():
    e = 0
    find = False
    while e == 0:
        try:
            description = input("What is the description of the expense you want to see?: ")
            e = 1
        except Exception:
            print("Give a valid value, please!")
    
    with open("expenses.txt", "r") as infile:
        for aline in infile:
            b = aline.split() # to get description
            what_you_want = b[3]  # find the description in the line
            if what_you_want[:len(description)] == description:     # we can compare list and str as letters.this line look if there is any similar letter in description and what_you_want begin left to right.İf there is one,it will catch.
                print(aline.strip())  # again if we dont use strip it will give line with square brackets
                find = True
    
    if find == False:
        print("There is no similar description for:",description)



def budget_alert():
    f = 0
    while f ==0:# Same as line 4
        try:
            print("1.change your budget values")
            print("2.Look for budget errors")
            choice=int(input("Decide what you want for your budget?(1-2):"))
            while choice not in range(1,3):
                print("give a valid choice please")
                choice=int(input("Select what you want"))
            f = 1
        except Exception:
            print("Give a valid value please!")

    if choice == 1:
        change_budget()
    elif choice ==2:                               #this function mostly is  menu
        control_budget()


def change_budget():   #this is extra function but i want to add
    budget ={"Food":1000,"Housing":1000,"Transportation":1000,"Education":1000,"Entertainment":1000,"Shopping":1000,"Other":1000}   #I can just give empty dictionary then append the keys with thier value, but i just want to do like this :)
    g = 0
    while g == 0:# Same as line 4
        try:
            Food_new = int(input("What is the budget for Food:"))
            Housing_new = int(input("What is the budget for Housing:"))
            Transportation_new = int(input("What is the budget for Transportation:"))
            Entertainment_new = int(input("What is the budget for Entertainment:"))           #they need to int because i will compore this things in control_budget function(of course the user want to do )
            Education_new = int(input("What is the budget for Education:"))
            Shopping_new = int(input("What is the budget for Shopping:"))
            Other_new = int(input("What is the budget for Other:"))
            print("Saved!")
            g = 1
        except Exception:
            print("Give a valid value please!")

    budget["Food"] =Food_new
    budget["Housing"] = Housing_new
    budget["Transportation"] = Transportation_new       #python allow to change the values of the key so reassign them
    budget["Entertainment"] = Entertainment_new
    budget["Education"] = Education_new
    budget["Shopping"] = Shopping_new
    budget["Other"] = Other_new

    with open("budget.txt","w") as file:     #this time i used write in order to delete previous and write new budget
        file.write("Food:"+"\t"+str(budget["Food"])+"\n")       
        file.write("Housing:"+"\t"+str(budget["Housing"])+"\n")                   #if i dont use new line they will be in one line
        file.write("Transportation:"+"\t"+str(budget["Transportation"])+"\n")
        file.write("Education:"+"\t"+str(budget["Education"])+"\n")                       #write this dictionary values into budget.txt
        file.write("Entertainment:"+"\t"+str(budget["Entertainment"])+"\n")
        file.write("Shopping:"+"\t"+str(budget["Shopping"])+"\n")                   #And i should need to convert this values into string because text files can get only str
        file.write("Other:"+"\t"+str(budget["Other"])+"\n")


def control_budget():
    infile = open("expenses.txt","r")
    aline=infile.readline()
    Food = 0
    Housing = 0
    Transportation = 0
    Education = 0
    Entertainment = 0
    Shopping = 0
    Other = 0                      #i used this in produce_bar_chart function so there is the explaination
    for aline in infile:
        b = aline.split()
        dataline = b[2]
        the_amount = b[1]
        if dataline == "Food":
            Food = Food + float(the_amount)
        elif dataline == "Housing":
            Housing = Housing + float(the_amount)
        elif dataline == "Transportation":
            Transportation = Transportation + float(the_amount)
        elif dataline == "Education":
            Education = Education + float(the_amount)
        elif dataline == "Entertainment":
            Entertainment =Entertainment + float(the_amount)
        elif dataline == "Shopping":
            Shopping = Shopping+ float(the_amount)
        elif dataline == "Other":
            Other = Other + float(the_amount)
    infile.close()


    budget ={"Food":1000,"Housing":1000,"Transportation":1000,"Education":1000,"Entertainment":1000,"Shooping":1000,"Other":1000}

    infilebudget=open("budget.txt","r")
    aline = infilebudget.readline
    for aline in infilebudget:
        c = aline.split()   # my budget.txt separate with tab
        name=c[0]  #get the category of budget
        value = c[1] # get the category of value
        if name == "Food:":
            budget["Food"]= value
        elif name == "Housing:":
            budget["Housing"]=value
        elif name == "Tranportation:":
            budget["Transportation"] = value
        elif name == "Education:":
            budget["Education"] = value                     # changing the key values in the budget dictionary
        elif name == "Entertainment:":
            budget["Entertainment"] = value
        elif name == "Shopping:":
            budget["Shopping"] = value
        elif name == "Other:":
            budget["Other"] = value
    infilebudget.close()

    a = 0    # i use accumulator for else statment
    if int(Food) > int(budget["Food"]):
        print("WARNING budget for Food exceeded")
        a=1
    if int(Housing) > int(budget["Housing"]):
        print("WARNING budget for Housing exceeded")
        a = 1
    if int(Transportation) > int(budget["Transportation"]):
        print("WARNING budget for Transportation exceeded")
        a = 1
    if int(Education) > int(budget["Education"]):                       #real check in the budget error
        print("WARNING budget for Education exceeded")
        a = 1
    if int(Entertainment) > int(budget["Entertainment"]):
        print("WARNING budget for Entertainment exceeded")
        a = 1
    if int(Shopping) > int(budget["Shopping"]):
        print("WARNING budget for Shopping exceeded")
        a = 1
    if int(Other) > int(budget["Other"]):
        print("WARNING budget for Other exceeded")
        a = 1
    elif a == 0:   # if i did not used then i cant write the error(it catch the error)
        print("There is no errors")  

while True:   ##if the user give invalid value                          ##for the menu
        print("\n--- Personal Expense Tracker ---")
        print("1. Add expenses")
        print("2. View expenses")
        print("3. Produce bar chart for expenses")             ##they are categories for our personal expense trainer     
        print("4. Search your expenses")
        print("5. Budget errors/Change your budget")
        print("6. Exit")
        
        choice = input("Select your choice (1-6): ")          ##to select what you want
        
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            produce_bar_chart()                                    ##the behind the scene with if else conditions we can do this
        elif choice == '4':
            search_expense()
        elif choice == '5':
            budget_alert()
        elif choice == '6':
            print("Saved,Have a nice day")
            break
        else:
            print("Wrong choice.Please try again")         #if user type unvalid characters.
