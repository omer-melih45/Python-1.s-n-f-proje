#students_grade = {"Ahmet":95,"Mehmet":50,"Sabri":70,"Mahmut":85,"Ceren":64,"Ramazan":87}
#a = students_grade

#for i in a.keys():
#    if students_grade[i] >= 85:
#        print(i,"has passed the exam")
#    else:
#        print(i,"has failed the exam")



#user_text = input("Enter your text please?")
#a = user_text.lower()

#alphabet = "abcdefgğhıijklmnoöprsştuüvyz"
#counter_dictionary= {}

#for i in a:
#    if i in alphabet:
#        if i in counter_dictionary:
#            counter_dictionary[i] = counter_dictionary[i] + 1
#        elif i == '':
#            del counter_dictionary[' ']
#        else:
#            counter_dictionary[i] = 1

#print(counter_dictionary)


#user_input = input("asd")
#wovels = {"a":0,"e":0,"ı":0,"i":0,"o":0,"ö":0,"u":0,"ü":0}

#for i in user_input:
#    if i in wovels:
#        wovels[i] = wovels[i]+1


#print(wovels)
#a = 1
#def factorial_counter(number):
#    a = 1
#    sum = 1
#    while a <= number: 
#        sum = sum * a
#        a = a + 1

#    print(sum)

#factorial_counter(52)

#anan = [1,3,64,8,5,95,2,46,0,6,2,99,6,3750,-1]

#a = 0
#for i in range(len(anan)):
#    if anan[i] < a:
#        a = anan[i]

#print(a)

#anan = "hello every body my name is markiplayer"
#a = []
#alphabet = "abcdefgğhıijklmnoöprsştuüvyz"
#for i in range(len(anan)):
#    if anan[i] in alphabet:
#        if anan[i] not in a:
#            a.append(anan[i])

#print(a)

#skibidi_toilet = [0,3,5,8,6,25,1]

#def find_your_number(sikibidi):
#    for i in range(len(skibidi_toilet)):
#        if skibidi_toilet[i] == sikibidi:
#            print("your number found in",i,"index first time")
#            break

#find_your_number(1)

#user_input=input("give your numbers to find the sum")
#a = user_input.split("-")
#b = 0
#for i in range(len(a)):
#    b = b + int(a[i])

#print(b/len(a))


#user_input = input("waht is your number?")
#a = user_input.strip()
#b = True
#for i in range(len(a)):
#    if a[i] != a[-(i+1)]:
#        print("your number is not palidorem")
#        b = False
#        break
#if b == True:
#    print("Your number is polidorme")

# a = True
# while a == True:
#     try:
#         b=float(input("Give a number please"))
#         print("Your number is",b)
#         a = False
#     except ValueError:
#         print("Give a valid value please!")


#user_input = str(input("Give your word or sentence"))
#b = user_input.lower()
#alphabet = "abcdefgğhıijklmnoöprsştuüvyz"
#motherfucker = {}
#a = b.strip()
#print(a)

#for i in a:
#    if i in alphabet:
#        if i in motherfucker:
#            motherfucker[i] = motherfucker[i] + 1
#        else:
#            motherfucker[i] = 1

#print(motherfucker)

#user_input=str(input("Give your book name:"))
#user_time = str(input("What year did you read this"))


#with open("anan.txt.txt","a") as file:
#    file.write(user_input+"\t"+user_time+"\n")

#print("Your",user_input,"has been saved!")

user_input_year = str(input("what year fo you want to get?"))

r = open("anan.txt.txt","r")
for i in r:
    line = i.split()
    data_book = line[0]
    data_year = line[1]
    if user_input_year == str(data_year):
        print(line)





        



    



            






    




