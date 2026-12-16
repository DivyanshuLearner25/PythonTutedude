message_1="LPC INTERNATIONAL ACADEMY  Head Boy Election 2026@ Candidates for Head Boy Election and their details :"
message_2="1. Name : Samar Verma & Symbol :📕📕, Nominated for : Head Boy, Class: 7th, Symbol : BOOK, Code for vote : SA07 @2. Name : Agam Patel & Symbol : 🖋️🖋️, Nominated for : Head Boy, Class: 7th, Symbol : PEN, Code for vote : AG07"
message_1_list=message_1.split("@")
message_2_list=message_2.split("@")
sep_details_list=[]
for k in range(len(message_2_list)):
    tem_list=message_2_list[k].split(",")
    sep_details_list.append(tem_list)
samar_vote=0
agam_vote=0
"""
for i in range(len(message_1_list)):
    print(message_1_list[i])
print(f"\033[32m {message_2_list[0]}\033[0m")
print(f"\033[31m {message_2_list[1]}\033[0m")
"""

for i in range(len(message_1_list)):
    print(message_1_list[i])
while True:
    
    print("📕📕 V/S 🖋️🖋️ ")
    print(">>>>>>>>>>> LPC IA <<<<<<<<<<<")
    print(f"\033[32m {sep_details_list[0][0],sep_details_list[0][4]}\033[0m")
    print(f"\033[33m {sep_details_list[1][0],sep_details_list[1][4]}\033[0m")
    print("==========================================================")
    list_of_code_of_vote=["sa07","ag07"]
    while True:
        vote_by_voter=input("Enter exact code for your best candidate :").lower()
        if vote_by_voter in list_of_code_of_vote:
            if vote_by_voter=="sa07":
                samar_vote+=1
            else:
                agam_vote+=1
            break
        else:
            print("You have entered a wrong code.Please Retry it.")
            print("==========================================================")
    password_to_next_round=""
    while password_to_next_round != "01":
        password_to_next_round=input("Enter pass to next round:").lower()
        if password_to_next_round=="01":
            print("\n\n\n\n\n\n\n\n")
            
            print("==========================================================")
            print(">>>>>>>>>>>>> \033[32m LPC HEAD Boy ELECTION 2026 \033[0m <<<<<<<<<<<<<<<<")
            print(">>>>>>>>>>>>> \033[32m NEXT VOTER \033[0m <<<<<<<<<<<<<<<<")
            
        elif password_to_next_round=="quit":
            break
        else:
            print(">>>>>>>>>>>>>Wrong Pass.<<<<<<<<<<<<<<<<")
    if password_to_next_round=="quit":
        break
    

total_vote= agam_vote + samar_vote
print("\n\n\n\n\n\n")
print("==========================================================")
print("Wow! Successfully System has Completed the election.")
print("==========================================================:")
user=input("\n\n\n\n\n\n:")
print(f"Total vote for head Boy Election : {total_vote}\n")
print("==========================================================")
print(">>>>>>>>>>>>> \033[32m Announcement \033[0m <<<<<<<<<<<<<<<<")
winner=0
if samar_vote > agam_vote :
    winner=0
else:
    winner= 1
a=input(":::::::::::::::::::::::::::::::::::::::::::::::::::")
print("Winner Details:")
for i in range (len(sep_details_list)):
    print(sep_details_list[winner][i])
print(">>>>>>>>>>>>> \033[32m LPC HEAD Boy ELECTION 2026 \033[0m <<<<<<<<<<<<<<<<")

a=input(":::::::::::::::::::::::::::::::::::::::::::::::::::: \n               \033[32m Complete Statistics \033[0m \n::::::::::::::::::::::::::::::::::::::::::::::::::")
print(f"\033[32m1.Samar Verma Total vote : {samar_vote},In percentage:{(samar_vote/total_vote)*100}\n\033[0m\033[31m2.Agam Patel Total vote: {agam_vote},In percentage:{(agam_vote/total_vote)*100}\n\033[0m")
print(">>>>>>>>>>>>> \033[32m LPC HEAD Boy ELECTION 2026 \033[0m <<<<<<<<<<<<<<<<")
    
print ("Thanks : Regards Divya the Vision")

