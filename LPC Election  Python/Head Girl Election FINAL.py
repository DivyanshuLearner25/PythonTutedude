message_1="LPC INTERNATIONAL ACADEMY  Head Girl Election 2026@ Candidates for Head Girl Election and their details :"
message_2="1. Name : Khushi Patel & Symbol :⚽⚽, Nominated for : Head Girl, Class: 7th, Symbol : Football, Code for vote : KH07 @2. Name : Alakh Patel & Symbol : 🏸🏸, Nominated for : Head Girl, Class: 7th, Symbol : Badminton Racket, Code for vote : AL07@3. Name : Akshara Sharma & Symbol : 🏏🏏, Nominated for : Head Girl, Class: 6th, Symbol : Bat & Ball, Code for vote : AK06"
message_1_list=message_1.split("@")
message_2_list=message_2.split("@")
sep_details_list=[]
for k in range(len(message_2_list)):
    tem_list=message_2_list[k].split(",")
    sep_details_list.append(tem_list)
khushi_vote=0
alakh_vote=0
akshara_vote=0
"""
for i in range(len(message_1_list)):
    print(message_1_list[i])
print(f"\033[32m {message_2_list[0]}\033[0m")
print(f"\033[31m {message_2_list[1]}\033[0m")
print(f"\033[33m {message_2_list[2]}\033[0m")
"""

for i in range(len(message_1_list)):
    print(message_1_list[i])
while True:
    
    print("⚽⚽ V/S 🏸🏸  V/S 🏏🏏")
    print(">>>>>>>>>>> LPC IA <<<<<<<<<<<")
    print(f"\033[32m {sep_details_list[0][0],sep_details_list[0][4]}\033[0m")
    print(f"\033[31m {sep_details_list[1][0],sep_details_list[1][4]}\033[0m")
    print(f"\033[33m {sep_details_list[2][0],sep_details_list[2][4]}\033[0m")
    print("==========================================================")
    list_of_code_of_vote=["kh07","al07","ak06"]
    while True:
        vote_by_voter=input("Enter exact code for your best candidate :").lower()
        if vote_by_voter in list_of_code_of_vote:
            if vote_by_voter=="kh07":
                khushi_vote+=1
            elif vote_by_voter=="al07":
                alakh_vote+=1
            else:
                akshara_vote+=1
            break
        else:
            print("You have entered a wrong code.Please Retry it.")
            print("==========================================================")
    password_to_next_round=""
    while password_to_next_round != "01":
        password_to_next_round=input("Enter pass to next round:").lower()
        if password_to_next_round=="01":
            print("\n\n\n\n\\\n\n\n\n\n\n\n\n")
            print("==========================================================")
            print(">>>>>>>>>>>>> \033[32m LPC HEAD GIRL ELECTION 2026 \033[0m <<<<<<<<<<<<<<<<")
            print(">>>>>>>>>>>>> \033[32m NEXT VOTER \033[0m <<<<<<<<<<<<<<<<")
            
        elif password_to_next_round=="quit":
            break
        else:
            print(">>>>>>>>>>>>>Wrong Pass.<<<<<<<<<<<<<<<<")
    if password_to_next_round=="quit":
        break
    

total_vote=akshara_vote + alakh_vote + khushi_vote
print("\n\n\n\n\n\n")
print("==========================================================")
print("Wow! Successfully System has Completed the election.")
print("==========================================================")
user=input("\n\n\n\n\n\n")
print(f"Total vote for head Girl Election : {total_vote}\n")
print("==========================================================")
print(">>>>>>>>>>>>> \033[32m Announcement \033[0m <<<<<<<<<<<<<<<<")
winner=0
if khushi_vote > alakh_vote and khushi_vote > akshara_vote:
    winner=0
elif alakh_vote > akshara_vote :
    winner= 1
else:
    winner=2
a=input(":::::::::::::::::::::::::::::::::::::::::::::::::::")
print("Winner Details:")
for i in range (len(sep_details_list)):
    print(sep_details_list[winner][i])
print(">>>>>>>>>>>>> \033[32m LPC HEAD GIRL ELECTION 2026 \033[0m <<<<<<<<<<<<<<<<")

a=input(":::::::::::::::::::::::::::::::::::::::::::::::::::: \n               \033[32m Complete Statistics \033[0m \n::::::::::::::::::::::::::::::::::::::::::::::::::")
print(f"\033[32m1.Khushi Patel Total vote : {khushi_vote},In percentage:{(khushi_vote/total_vote)*100}\n\033[0m\033[31m2.Alakh Patel Total vote: {alakh_vote},In percentage:{(alakh_vote/total_vote)*100}\n\033[0m\033[33m3.Akshara Sharma Total vote : {akshara_vote},In percentage:{(akshara_vote/total_vote)*100}\033[0m ")
print(">>>>>>>>>>>>> \033[32m LPC HEAD GIRL ELECTION 2026 \033[0m <<<<<<<<<<<<<<<<")
    
print ("Thanks : Regards Divya the Vision")

