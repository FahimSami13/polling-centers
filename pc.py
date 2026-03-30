print("Welcome to Polling Center Information System")
while True:
    try:
        contacts=input("Do you want to see the contact details of Ptl Comds? (yes/no): ").lower()
        if contacts == 'yes':
            print("List of Ptl Comds:\n1. Ptl Comd : Lt Md Fahim Al Azad \nPhone : 01625561478 \nPtl 2IC : Sgt Atiqur Rahman \nPhone : 01714774742 \n2. Ptl Comd : WO Kamal Hossein \nPhone : 01836005122 \nPtl 2IC : Sgt Md Al Amin \nPhone : 01343112117 \n3. Ptl Comd : SWO Awlad Hossain \nPhone : 01779732886 \nPtl 2IC : Md Nurul Amin \nPhone : 01747618695 \nList of Magistrates: \n1. Miss Shilpi Rani Ray \nPhone : 01720-995615 \n2. A.K.M. Rayhanur Rahman \nPhone : 01721962812 \n3. Dev Kumar Pal \nPhone : 01770232723 \nPolice Striking Force : \n1. Striking Force 1 :\nComd : Inspector Md Abdus Salim - 01716794477 \n2IC : ASI Md Forhad Hossain - 01987119980 \nResp Polling Centers: 158-172 & 180-186 \n2. Striking Force 2 :\nComd : Inspector Md Shafiqul Goni Shabu - 01717671845 \n2IC : ASI Shofiul Islam - 01921565879 \nResp Polling Centers: 173-178 & 187-197  \nBGB Comd : N/Sub Md Monir Hossain - 01765541937  \nAnsar Comd : Monir Saheb - 01914128624" )
            break
        elif contacts == 'no':
            break
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")
    except ValueError:
        print("Invalid input. Please enter 'yes' or 'no'.")
        break
   
print("Name of Ptl Comds:\n1. Ptl Comd : Lt Md Fahim Al Azad \n2. Ptl Comd : WO Kamal Hossein \n3. Ptl Comd : SWO Awlad Hossain \n4. Exit")
while True:
    try:
        comd = int(input("Please Enter Your Choice :"))
        if 1 <= comd <= 4:
            break
        else:
            print("Invalid Comd No. Please enter a number between 1 and 4.")
    except ValueError:
        print("Invalid input. Please enter a number.")
        
if comd == 4:
    print("Thank you for using the Polling Center Information System. Goodbye!")
elif comd == 1:
    comd1_centers={158: {'Center Name': 'Alfadanga Asaduzzaman Girls High School', 'Loc':'Buraich', 'Number of Rooms': 6, 'Voters':'Both', 'Vulnerability':'High', 'Tgt Criminals' : 'Abdul Mannan Abbas & Moniruzzaman Monir', 'Presiding Officer' : 'Torun Boshu', 'Mbl No':'01812380565', 'Magistrate' : 'Miss Shilpi Rani Ray - 01720-995615', 'Police Mbl Team' : 1, 'Police Mbl Team In Charge' : 'TI Md Jalal Uddin Rumi - 01320045224', 'Police Mbl team 2IC' : 'SI Md Monjurul Islam - 01913490982', 'Static Duty Police' : 'Farhad Hossain Mia - 01716015687', 'Ansar Sec Comd' : 'SM Anarul Islam - 01923139588', 'GeoLoc':'https://maps.app.goo.gl/Bj4VWjfEtwJC3hW89'}, 
    159: {'Center Name': 'Noapara Govt Primary School', 'Loc':'Noapara', 'Number of Rooms':4 , 'Voters':'Male', 'Vulnerability':'None', 'Presiding Officer' : 'Sagor Hossain Soikot', 'Mbl No':'01714071064', 'Magistrate' : 'Miss Shilpi Rani Ray - 01720-995615', 'Police Mbl Team' : 1, 'Police Mbl Team In Charge' : ' TI Md Jalal Uddin Rumi - 01320045224 ', 'Police Mbl team 2IC' : ' SI Md Monjurul Islam - 01913490982 ', 'Static Duty Police' : 'SI Md Shohrab Hossain - 01710252686', 'Ansar Sec Comd' : 'Foysal Ahmed - 01581289238','GeoLoc':'https://maps.app.goo.gl/iBC52XkYWzLr8XKh6'}, 
    160: {'Center Name': 'Noapara Secondary School', 'Loc':'Noapara', 'Number of Rooms':4 , 'Voters':'Female','Vulnerability':'None', 'Presiding Officer' : 'Md Mozammel Haque', 'Mbl No':'01786687387', 'Magistrate' : 'Miss Shilpi Rani Ray - 01720-995615', 'Police Mbl Team' : 1,'Police Mbl Team In Charge' : ' TI Md Jalal Uddin Rumi - 01320045224 ', 'Police Mbl team 2IC' : ' SI Md Monjurul Islam - 01913490982 ', 'Static Duty Police' : 'SI Nur Mohammad - 01911540702', 'Ansar Sec Comd' : 'Kaiyum Kazi - 01745022658','GeoLoc':'https://maps.app.goo.gl/UCCrPG87ohjBzo626'}, 
    161: {'Center Name': 'Dokkhin Kushumdi Govt Primary School', 'Loc':'Kushumdi', 'Number of Rooms':5 , 'Voters':'Both','Vulnerability':'High', 'Tgt Criminals' : 'Abdul Mannan Abbas & Moniruzzaman Monir', 'Presiding Officer' : 'Md Abdus Salam', 'Mbl No':'01888395595', 'Magistrate' : 'Miss Shilpi Rani Ray - 01720-995615', 'Police Mbl Team' : 1, 'Police Mbl Team In Charge' : ' TI Md Jalal Uddin Rumi - 01320045224 ', 'Police Mbl team 2IC' : ' SI Md Monjurul Islam - 01913490982 ', 'Static Duty Police' : 'Shariful Islam - 01736703110', 'Ansar Sec Comd' : 'Md Amin Shikdar - 01682138472', 'GeoLoc':'https://maps.app.goo.gl/hjtM2utRRhg5M49a9'}, 
    162: {'Center Name': 'Alfadanga Arifuzzaman Pilot Govt High School', 'Loc':'Alfadanga', 'Number of Rooms':6 , 'Voters':'Both','Vulnerability':'High', 'Tgt Criminals' : 'Abdul Mannan Abbas & Moniruzzaman Monir', 'Presiding Officer' : 'Muhammad Alamgir Hossain', 'Mbl No':'01717547480', 'Police Mbl Team' : 1, 'Police Mbl Team In Charge' : ' TI Md Jalal Uddin Rumi - 01320045224 ', 'Magistrate' : 'Miss Shilpi Rani Ray - 01720-995615', 'Police Mbl team 2IC' : ' SI Md Monjurul Islam - 01913490982 ', 'Static Duty Police' : 'Amitav Mondol - 01780004143', 'Ansar Sec Comd' : ' Shakil - 01727083625' , 'GeoLoc':'https://maps.app.goo.gl/VRUaqKtoyJu3vBui7'}, 
    163: {'Center Name': 'Alfadanga Govt Degree College', 'Loc':'Alfadanga', 'Number of Rooms':4 , 'Voters':'Both','Vulnerability':'None', 'Presiding Officer' : 'Md Harun-Ur-Rashid', 'Mbl No':'01712641732', 'Magistrate' : 'Miss Shilpi Rani Ray - 01720-995615','Police Mbl Team' : 1, 'Police Mbl Team In Charge' : ' TI Md Jalal Uddin Rumi - 01320045224 ', 'Police Mbl team 2IC' : ' SI Md Monjurul Islam - 01913490982 ', 'Static Duty Police' : 'Dipongkor Sarkar - 01726807250', 'Ansar Sec Comd' : ' A.Razzak Hossain Molla - 01948909944','GeoLoc':'https://maps.app.goo.gl/WCKVNqXQxDudw9ew7'}, 
    164: {'Center Name':'Shukurhata Govt Primary School', 'Loc':'Shukurhata', 'Number of Rooms':5, 'Voters':'Both','Vulnerability':'None', 'Presiding Officer' : 'Md Motiar Rahman', 'Mbl No':'01719567239', 'Magistrate' : 'Miss Shilpi Rani Ray - 01720-995615','Police Mbl Team' : 2, 'Police Mbl Team In Charge' : ' Inspector Md Javed Masud - 01712011042 ', 'Police Mbl team 2IC' : ' SI Md Mamunur Rashid - 01718858653 ', 'Static Duty Police' : 'Md Israfil Hossain - 01950896152', 'Ansar Sec Comd' : 'Md Robiul Sardar - 01736602030', 'GeoLoc':'https://maps.app.goo.gl/btyZZx1dvmtvptM86'},
    165: {'Center Name':'Mohishar Ghop Govt Primary School', 'Loc':'Mohishar Ghop', 'Number of Rooms':5, 'Voters':'Both','Vulnerability':'None', 'Presiding Officer' : 'Md Mahbubur Rahman', 'Mbl No':'01717195676','Magistrate' : 'Miss Shilpi Rani Ray - 01720-995615', 'Police Mbl Team' : 2,'Police Mbl Team In Charge' : ' Inspector Md Javed Masud - 01712011042 ', 'Police Mbl team 2IC' : ' SI Md Mamunur Rashid - 01718858653 ', 'Static Duty Police' : 'Md Akram Hossain - 01732899877', 'Ansar Sec Comd' : 'Md Risalat Molla - 01872150614', 'GeoLoc':'https://maps.app.goo.gl/B5bofnrN1Np9f5yB9'},
    166: {'Center Name':'Jatigram M.M. Secondary School', 'Loc':'Jatigram', 'Number of Rooms':5, 'Voters':'Both','Vulnerability':'None', 'Presiding Officer' : 'Somor Kumar Bissash', 'Mbl No':'01727352890', 'Magistrate' : 'Miss Shilpi Rani Ray - 01720-995615', 'Police Mbl Team' : 2, 'Police Mbl Team In Charge' : ' Inspector Md Javed Masud - 01712011042 ', 'Police Mbl team 2IC' : ' SI Md Mamunur Rashid - 01718858653 ', 'Static Duty Police' : 'Md Abdur Roub Khan - 01937040724', 'Ansar Sec Comd' : 'Md Abdullah - 01914580783', 'GeoLoc':'https://maps.app.goo.gl/QMzCMFd1DJDSinB26'},
    180: {'Center Name':'Mala Shahid Asaduzzaman High School', 'Loc':'Mala','Number of Rooms':7, 'Voters':'Both','Vulnerability':'None', 'Presiding Officer' : 'Monirul Islam', 'Mbl No':'01712677302', 'Magistrate' : 'Miss Shilpi Rani Ray - 01720-995615', 'Police Mbl Team' : 2, 'Police Mbl Team In Charge' : 'Inspector Md Javed Masud - 01712011042', 'Police Mbl team 2IC' : 'SI Md Mamunur Rashid - 01718858653', 'Static Duty Police' : 'Sri Babul Chondro Ray - 01758114933', 'Ansar Sec Comd' : 'Md Nasir Uddin - 01936737043', 'GeoLoc':'https://maps.app.goo.gl/GpYXKqcu4Ts2kmwA6'},
    181: {'Center Name':'Togorbondo Govt Primary School','Loc':'Togorbondo','Number of Rooms':6, 'Voters':'Both','Vulnerability':'None', 'Presiding Officer' : 'Md Aslam Hossain', 'Mbl No':'01720579212', 'Magistrate' : 'Miss Shilpi Rani Ray - 01720-995615', 'Police Mbl Team' : 2, 'Police Mbl Team In Charge' : ' Inspector Md Javed Masud - 01712011042 ', 'Police Mbl team 2IC' : ' SI Md Mamunur Rashid - 01718858653 ', 'Static Duty Police' : 'Md Shafiqul Islam - 01911761820', 'Ansar Sec Comd' : 'Md Milon Molla - 01728068260', 'GeoLoc':'https://maps.app.goo.gl/FLLbEMcpJBnMFnus8'},
     182:{'Center Name':'Shohid Muktijoddha Smrity Biddapith', 'Loc':'Tita', 'Number of Rooms':3, 'Voters':'Both','Vulnerability':'None', 'Presiding Officer' : 'Md Abdur Rob', 'Mbl No':'01719606908', 'Magistrate': 'Dev Kumar Pal - 01770232723', 'Police Mbl Team' : 2, 'Police Mbl Team In Charge' : ' Inspector Md Javed Masud - 01712011042 ', 'Police Mbl team 2IC' : ' SI Md Mamunur Rashid - 01718858653 ', 'Static Duty Police' : 'SI Mafizul Islam - 01798613068', 'Ansar Sec Comd' : 'Nur Hassan - 01756775203','GeoLoc':'https://maps.app.goo.gl/Hhtas2hp7gmbxLFdA'},
                   183:{'Center Name':'Tita Panail Govt Primary School', 'Loc':'Tita Panail', 'Number of Rooms':4, 'Voters':'Both','Vulnerability':'High', 'Tgt Criminal' : 'Md Imam Hossain Shipon (Ex Chairman of Tagarbondo Union)', 'Presiding Officer' : 'Md Sarwar Hossain', 'Mbl No':'01710995265', 'Magistrate': 'Dev Kumar Pal - 01770232723', 'Police Mbl Team' : 2, 'Police Mbl Team In Charge' : ' Inspector Md Javed Masud - 01712011042 ', 'Police Mbl team 2IC' : ' SI Md Mamunur Rashid - 01718858653 ', 'Static Duty Police' : 'SI Md Iqbal Hossain - 01716063803', 'Ansar Sec Comd' : 'Md Muzahid - 01870429136', 'GeoLoc':'https://maps.app.goo.gl/JcbKCPA6LCKdSmQc6'},
                              }
   
    while True:
        while True:
            try:
                choice = int(input("Please Enter Your Choice : \n1. To see all polling centers\n2. To search by center number\n"))
                if choice in [1, 2]:
                    break
                else:
                    print("Invalid choice. Please enter 1 or 2.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        if choice==1:
            for center_no,details in comd1_centers.items():
                    print(f"Center No : {center_no}")
                    for key,value in details.items():
                        print(f"{key} : {value}")
        elif choice==2:
            while True:
                while True:
                    try:
                        center_no = int(input("Please enter the center number:"))
                        if center_no in comd1_centers:
                            break
                        else:
                            print("Center not found. Please try again.")
                    except ValueError:
                        print("Invalid input. Please enter a number.")
                if center_no in comd1_centers:
                    print(f"Center No: {center_no}")
                    for key,value in comd1_centers[center_no].items():
                        print(f"{key} : {value}")
                else:
                    print("Center not found")
                    
                search_again = input("\nDo you want to search another center? (yes/no): ").lower()
                if search_again != 'yes':
                    break

       
        go_back = input("\nDo you want to go back to menu? (yes/no): ").lower()
        if go_back != 'yes':
            break
       
          
elif comd == 3:
    comd2_centers={ 167:{'Center Name':'Gopalpur Baytul Falad Dakhil Madrasa', 'Loc':'Gopalpur', 'Number of Rooms':4 , 'Voters':'Male', 'Vulnerability':'None', 'Presiding Officer' : 'Md Abdur Razzak Rasel', 'Mbl No':'01842581050', 'Magistrate': 'Dev Kumar Pal - 01770232723', 'Police Mbl Team' : 3, 'Police Mbl Team In Charge' : 'SI Shahidul Islam - 01738540347', 'Police Mbl team 2IC' : 'Md Tanvir Ahmed Khan - 01734646889', 'Static Duty Police' : 'Md Kamal Uddin - 01728156672', 'Ansar Sec Comd' : 'Md Arif Molla - 01839385628', 'GeoLoc':'https://maps.app.goo.gl/hUZhsJbDvk9bHGdQA'},
    168:{'Center Name': 'Gopalpur Govt Primary School', 'Loc':'Gopalpur', 'Number of Rooms':5 , 'Voters':'Female', 'Vulnerability':'None','Presiding Officer' : 'KM Tarikul Islam', 'Mbl No':'01731868627', 'Magistrate': 'Dev Kumar Pal - 01770232723', 'Police Mbl Team' : 3 , 'Police Mbl Team In Charge' : ' SI Shahidul Islam - 01738540347 ', 'Police Mbl team 2IC' : ' Md Tanvir Ahmed Khan - 01734646889 ', 'Static Duty Police' : 'Md Sharif Hossain - 01647879536', 'Ansar Sec Comd' : 'Md Mikail Mia - 01628494036', 'GeoLoc':'https://goo.gl/maps/o1w9D8PczBd6nkKD6'},
    169:{'Center Name': 'Kamargram Govt Primary School', 'Loc':'Kamargram', 'Number of Rooms':4 , 'Voters':'Male', 'Vulnerability':'None','Presiding Officer' : 'Md Rafiqul Islam', 'Mbl No':'01730929077', 'Magistrate': 'Dev Kumar Pal - 01770232723', 'Police Mbl Team' : 3, 'Police Mbl Team In Charge' : ' SI Shahidul Islam - 01738540347 ', 'Police Mbl team 2IC' : ' Md Tanvir Ahmed Khan - 01734646889 ', 'Static Duty Police' : 'Shoaibor Rahman Sardar - 01914154628', 'Ansar Sec Comd' : 'Md Amirul Kazi - 01751974543', 'GeoLoc':'https://maps.app.goo.gl/d4Zjx2bt7LTpEdo9A'},
    170:{'Center Name': 'Kamargram Kanchon Academy', 'Loc':'Kamargram', 'Number of Rooms':5 , 'Voters':'Female', 'Vulnerability':'None','Presiding Officer' : 'A.K.M. Masudul Hasan', 'Mbl No':'01875855899', 'Magistrate': 'Dev Kumar Pal - 01770232723', 'Police Mbl Team' : 3, 'Police Mbl Team In Charge' : ' SI Shahidul Islam - 01738540347 ', 'Police Mbl team 2IC' : ' Md Tanvir Ahmed Khan - 01734646889 ', 'Static Duty Police' : 'Nur Mohammad Seikh - 01916338511', 'Ansar Sec Comd' : 'Md Monirul Islam - 01822023772', 'GeoLoc':'https://maps.app.goo.gl/PcRsKvNTVEUSEC3fA'},
    171:{'Center Name': 'Kuchiagram Govt Primary School', 'Loc':'Kuchiagram', 'Number of Rooms':4 , 'Voters':'Both', 'Vulnerability':'None','Presiding Officer' : 'Touhidul Islam', 'Mbl No':'01774558652', 'Magistrate': 'Dev Kumar Pal - 01770232723', 'Police Mbl Team' : 4,'Police Mbl Team In Charge' : 'SI Md Wasek Mia - 01715831705', 'Police Mbl team 2IC' : 'Md Moniruzzaman - 01714762855', 'Static Duty Police' : 'Md Harun Ur Rashid - 01721066759', 'Ansar Sec Comd' : 'Lal Mia - 01915029763', 'GeoLoc':'https://maps.app.goo.gl/HzxvHrYaFEDzoFGYA'},
    172:{'Center Name': 'Paragram Govt Primary School', 'Loc':'Paragram', 'Number of Rooms':7 , 'Voters':'Both', 'Vulnerability':'None','Presiding Officer' : 'Md Mohsin Mia', 'Mbl No':'01716368167', 'Magistrate': 'Dev Kumar Pal - 01770232723', 'Police Mbl Team' : 4, 'Police Mbl Team In Charge' : 'SI Md Wasek Mia - 01715831705', 'Police Mbl team 2IC' : 'Md Moniruzzaman - 01714762855', 'Static Duty Police' : 'Mamun Shikdar - 01732777159', 'Ansar Sec Comd' : 'Md Nawsher Molla - 01924505089', 'GeoLoc':'https://maps.app.goo.gl/wgRAX3tT6zgJspFB6'},
    173:{'Center Name':'Mirgonj Govt Primary School', 'Loc':'Mirgonj', 'Number of Rooms':6, 'Voters':'Both', 'Vulnerability':'None','Presiding Officer' : 'Md Imdad Hossain', 'Mbl No':'01721068788', 'Magistrate' : 'A.K.M.Rayhanur Rahman - 01721962812', 'Police Mbl Team' : 1, 'Police Mbl Team In Charge' : ' TI Md Jalal Uddin Rumi - 01320045224 ', 'Police Mbl team 2IC' : ' SI Md Monjurul Islam - 01913490982 ', 'Static Duty Police' : ' ASI Md Selim Reja - 01710147504', 'Ansar Sec Comd' : 'Md Nazmul Sheikh - 01329804841',  'GeoLoc':'https://maps.app.goo.gl/aqRoZA9dcPvuaU3E9'},
                   174:{'Center Name':'Helenchahati Kuthurakandi High School', 'Loc':'Kuthurakandi', 'Number of Rooms':5, 'Voters':'Both', 'Vulnerability':'None','Presiding Officer' : 'Zenarul Islam', 'Mbl No':'01785488595', 'Magistrate' : 'A.K.M.Rayhanur Rahman - 01721962812', 'Police Mbl Team' : 4 ,'Police Mbl Team In Charge' : 'SI Md Wasek Mia - 01715831705', 'Police Mbl team 2IC' : 'Md Moniruzzaman - 01714762855', 'Static Duty Police' : 'Kabir Uddin Talukdar - 01712384155', 'Ansar Sec Comd' : 'Riazul - 01918810285', 'GeoLoc':'https://maps.app.goo.gl/xXWAHfAFagVvZP6P7?g_st=aw'},
                   175:{'Center Name':'Shialdi Alem Madrasa', 'Loc':'Shialdi', 'Number of Rooms':7, 'Voters':'Both', 'Vulnerability':'None','Presiding Officer' : 'A.M.M. Mostafizul Islam', 'Mbl No':'01712715799', 'Magistrate' : 'A.K.M.Rayhanur Rahman - 01721962812', 'Police Mbl Team' : 4, 'Police Mbl Team In Charge' : ' SI Md Wasek Mia - 01715831705 ', 'Police Mbl team 2IC' : ' Md Moniruzzaman - 01714762855 ', 'Static Duty Police' : ' Md Rafiqul Islam - 01716392474', 'Ansar Sec Comd' : 'Shawrup Ray - 01928165522', 'GeoLoc':'https://maps.app.goo.gl/vop5NsTsL5sQU21x8?g_st=aw'},
                   176:{'Center Name':'Joydevpur Govt Primary School', 'Loc':'Joydevpur', 'Number of Rooms':4, 'Voters':'Both', 'Vulnerability':'None','Presiding Officer' : 'Pranbondhu Bissash', 'Mbl No':'01714776022', 'Magistrate' : 'A.K.M.Rayhanur Rahman - 01721962812', 'Police Mbl Team' : 4,'Police Mbl Team In Charge' : ' SI Md Wasek Mia - 01715831705 ', 'Police Mbl team 2IC' : ' Md Moniruzzaman - 01714762855 ', 'Static Duty Police' : 'Md Monirul Islam - 01917604470', 'Ansar Sec Comd' : 'Md Jahidul Seikh - 01973173554', 'GeoLoc':'https://maps.app.goo.gl/jo8TfgnPF213oWDW9'},
                   177:{'Center Name':'Barangkula High School', 'Loc':'Barangkula', 'Number of Rooms':6, 'Voters':'Both', 'Vulnerability':'None','Presiding Officer' : 'Kishore Shen', 'Mbl No':'01714530883', 'Magistrate' : 'A.K.M.Rayhanur Rahman - 01721962812', 'Police Mbl Team' : 4, 'Police Mbl Team In Charge' : ' SI Md Wasek Mia - 01715831705 ', 'Police Mbl team 2IC' : ' Md Moniruzzaman - 01714762855 ', 'Static Duty Police' : 'At SI Mohammad Roton - 01956316181', 'Ansar Sec Comd' : 'Md Habibullah - 01329126100', 'GeoLoc':'https://goo.gl/maps/QrSnEaFotie3PyjN6'},
                   179:{'Center Name':'Kholabaria Govt Primary School', 'Loc':'Kholabaria', 'Number of Rooms':2, 'Voters':'Both', 'Vulnerability':'High', 'Tgt Criminals' : 'Md Parvez & Khijir Ahmed','Presiding Officer' : 'Md Anowar Hossain', 'Mbl No':'01745950112', 'Magistrate' : 'A.K.M.Rayhanur Rahman - 01721962812', 'Police Mbl Team' : 3, 'Police Mbl Team In Charge' : ' SI Shahidul Islam - 01738540347 ', 'Police Mbl team 2IC' : ' Md Tanvir Ahmed Khan - 01734646889 ', 'Static Duty Police' : 'Ador Hossain - 01910306561', 'Ansar Sec Comd' : 'Md Nayeem Islam - 01404131162', 'GeoLoc':'https://maps.app.goo.gl/bUGf6AzS6h33U6pe8'},
                   184:{'Center Name':'United Academy', 'Loc':'Panail', 'Number of Rooms':4, 'Voters':'Male', 'Vulnerability':'None','Presiding Officer' : 'Md Nazim Uddin Molla', 'Mbl No':'01724526458', 'Magistrate': 'Dev Kumar Pal - 01770232723', 'Police Mbl Team' : 3, 'Police Mbl Team In Charge' : ' SI Shahidul Islam - 01738540347 ', 'Police Mbl team 2IC' : ' Md Tanvir Ahmed Khan - 01734646889 ', 'Static Duty Police' : 'Muhammad A. Aowal - 01917099502', 'Ansar Sec Comd' : 'Seikh Abdullah - 01743286288', 'GeoLoc':'https://maps.app.goo.gl/nTu79gsJQZZCCdiS8'},
                   185:{'Center Name':'Panail Govt Primary School', 'Loc':'Panail', 'Number of Rooms':5, 'Voters':'Female', 'Vulnerability':'None','Presiding Officer' : 'Oli Ahmed Tushar', 'Mbl No':'01777647143', 'Magistrate': 'Dev Kumar Pal - 01770232723', 'Police Mbl Team' : 3, 'Police Mbl Team In Charge' : ' SI Shahidul Islam - 01738540347 ', 'Police Mbl team 2IC' : ' Md Tanvir Ahmed Khan - 01734646889 ', 'Static Duty Police' : 'Md Jamil Chowdhury - 01781484990', 'Ansar Sec Comd' : 'Rasel Mia - 01739924751', 'GeoLoc':'https://maps.app.goo.gl/6G254QiiQDef3mZe6?g_st=aw'},
                   186:{'Center Name':'Chordanga Govt Primary School', 'Loc':'Chordanga', 'Number of Rooms':5, 'Voters':'Both', 'Vulnerability':'None','Presiding Officer' : 'Seikh Lutfur Rahman', 'Mbl No':'01713530999', 'Magistrate': 'Dev Kumar Pal - 01770232723', 'Police Mbl Team' : 3, 'Police Mbl Team In Charge' : ' SI Shahidul Islam - 01738540347 ', 'Police Mbl team 2IC' : ' Md Tanvir Ahmed Khan - 01734646889', 'Static Duty Police' : 'Md Mubin Mia - 019103065614', 'Ansar Sec Comd' : 'Liton Hossain - 01850637383','GeoLoc':'https://maps.app.goo.gl/gCk4tUnMn7Wm7WNaA'}
                   }
    while True:
        while True:
            try:
                choice = int(input("Please Enter \n1. To see all polling centers\n2. To search by center number\n"))
                if choice in [1, 2]:
                    break
                else:
                    print("Invalid choice. Please enter 1 or 2.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        if choice==1:
            for center_no,details in comd2_centers.items():
                print(f"Center No : {center_no}")
                for key,value in details.items():
                    print(f"{key} : {value}")
        elif choice==2:
            while True:
                while True:
                    try:
                        center_no = int(input("Please enter the center number:"))
                        if center_no in comd2_centers:
                            break
                        else:
                            print("Center not found. Please try again.")
                    except ValueError:
                        print("Invalid input. Please enter a number.")
                if center_no in comd2_centers:
                    print(f"Center No: {center_no}")
                    for key,value in comd2_centers[center_no].items():
                        print(f"{key} : {value}")
                else:
                        print("Center not found")
                
                search_again = input("\nDo you want to search another center? (yes/no): ").lower()
                if search_again != 'yes':
                    break
        
        go_back = input("\nDo you want to go back to menu? (yes/no): ").lower()
        if go_back != 'yes':
            break

elif comd == 2:
    comd3_centers={178:{'Center Name':'Helencha High School', 'Loc':'Helencha', 'Number of Rooms':7, 'Voters':'Both', 'Vulnerability':'None','Presiding Officer' : 'Seikh Md Touhidul Islam', 'Mbl No':'01516156479', 'Magistrate' : 'A.K.M.Rayhanur Rahman - 01721962812','Police Mbl Team' : 4, 'Police Mbl Team In Charge' : ' SI Md Wasek Mia - 01715831705 ', 'Police Mbl team 2IC' : ' Md Moniruzzaman - 01714762855 ', 'Static Duty Police' : 'Md Selim Mridha - 01716632358', 'Ansar Sec Comd' : 'Md Anisur Rahman - 01933604920', 'GeoLoc':'https://maps.app.goo.gl/Rxcx3FDMpFmo2NpW7'},
                   187: {'Center Name':'Shirgram Govt Primary School', 'Loc':'Uttor Shirgram', 'Number of Rooms':4, 'Voters':'Male', 'Vulnerability':'None','Presiding Officer' : 'Shikdar Khurshed Alam', 'Mbl No':'01728628309', 'Magistrate' : 'A.K.M.Rayhanur Rahman - 01721962812','Police Mbl Team' :4 , 'Police Mbl Team In Charge' : ' SI Md Wasek Mia - 01715831705 ', 'Police Mbl team 2IC' : ' Md Moniruzzaman - 01714762855 ', 'Static Duty Police' : 'Md Tohidul Islam - 01727647742', 'Ansar Sec Comd' : 'Md Nasir Seikh - 01604578495', 'GeoLoc':'https://maps.app.goo.gl/wSKW3Z5P8shqgkNCA?g_st=aw'},
    188: {'Center Name':'Shirgram Bohumukhi High School', 'Loc':'Shirgram', 'Number of Rooms':5, 'Voters':'Female', 'Vulnerability':'None','Presiding Officer' : 'Touhidul Islam', 'Mbl No':'01714396359', 'Magistrate' : 'A.K.M.Rayhanur Rahman - 01721962812', 'Police Mbl Team' :4 , 'Police Mbl Team In Charge' : ' SI Md Wasek Mia - 01715831705 ', 'Police Mbl team 2IC' : ' Md Moniruzzaman - 01714762855 ', 'Static Duty Police' : 'Johirul Islam - 01785906606', 'Ansar Sec Comd' : 'Md Mahbubur Rahman - 01930425396', 'GeoLoc':'https://goo.gl/maps/kn21fFGwdokkNQa18'},
        189: {'Center Name':'Tonarchor Govt Primary School', 'Loc':'Tonarchor', 'Number of Rooms':7, 'Voters':'Both', 'Vulnerability':'None','Presiding Officer' : 'Kartrik Chondro Dash', 'Mbl No':'01718920358', 'Magistrate' : 'A.K.M.Rayhanur Rahman - 01721962812','Police Mbl Team' : 5, 'Police Mbl Team In Charge' : 'Inspector Md Mamunur Rashid - 01712910690', 'Police Mbl team 2IC' : 'SI Somir Kumar Hor - 01677576286', 'Static Duty Police' : 'Al Amin Akondo - 01761282747', 'Ansar Sec Comd' : 'Md Alamin Molla - 01783408113', 'GeoLoc':'https://maps.app.goo.gl/bvaqssqugerf6Ppm8'},
    190: {'Center Name':'Dighol Bana Govt Primary School', 'Loc':'Dighol Bana', 'Number of Rooms':4, 'Voters':'Both', 'Vulnerability':'None','Presiding Officer' : 'Md Tarequzzaman', 'Mbl No':'01774457533', 'Magistrate' : 'A.K.M.Rayhanur Rahman - 01721962812', 'Police Mbl Team' : 5, 'Police Mbl Team In Charge' : 'Inspector Md Mamunur Rashid - 01712910690', 'Police Mbl team 2IC' : 'SI Somir Kumar Hor - 01677576286', 'Static Duty Police' : 'Md Lutfor Rahman - 01625646393', 'Ansar Sec Comd' : 'Md Hasanur Rahman - 01712249037', 'GeoLoc':'https://maps.app.goo.gl/Y2LrKFuHGx7UpWMPA'},
    191: {'Center Name':'Belbana Govt Primary School', 'Loc':'Belbana', 'Number of Rooms':5, 'Voters':'Male', 'Vulnerability':'None','Presiding Officer' : 'Belayet Hossain', 'Mbl No':'01755584882', 'Magistrate' : 'A.K.M.Rayhanur Rahman - 01721962812','Police Mbl Team' : 5,'Police Mbl Team In Charge' : ' Inspector Md Mamunur Rashid- 01712910690', 'Police Mbl team 2IC' : ' SI Somir Kumar Hor-01677576286', 'Static Duty Police' : 'Md Nazrul Islam - 01719665818', 'Ansar Sec Comd' : 'Md Shakil - 0164556928', 'GeoLoc':'https://maps.app.goo.gl/U8kLEDwxyA239UsC8?g_st=aw'},
    192: {'Center Name':'Bana M.A. Majid High School', 'Loc':'Belbana', 'Number of Rooms':6, 'Voters':'Female', 'Vulnerability': 'High', 'Tgt Criminals' : 'Abu Taleb Molla & Solaiman', 'Presiding Officer' : 'Md Miraz Mia', 'Mbl No':'01738863497', 'Magistrate' : 'A.K.M.Rayhanur Rahman - 01721962812', 'Police Mbl Team' : 5,'Police Mbl Team In Charge' : ' Inspector Md Mamunur Rashid- 01712910690', 'Police Mbl team 2IC' : ' SI Somir Kumar Hor- 01677576286', 'Static Duty Police' : 'Md Asheke Rasul Arif - 01757777518', 'Ansar Sec Comd' : 'Yasin Molla - 01604580083', 'GeoLoc':'https://maps.app.goo.gl/pRBBjioLYXYiucXk8'},
    193: {'Center Name':'Jogiborat Govt Primary School', 'Loc':'Jogiborat', 'Number of Rooms':5, 'Voters':'Both', 'Vulnerability':'High', 'Tgt Criminal' : 'Md Rafiqul Islam' ,'Presiding Officer' : 'Mollik Md Shahiduzzaman', 'Mbl No':'01717245809', 'Magistrate' : 'A.K.M.Rayhanur Rahman - 01721962812', 'Police Mbl Team' : 5, 'Police Mbl Team In Charge' : 'Inspector Md Mamunur Rashid - 01712910690', 'Police Mbl team 2IC' : 'SI Somir Kumar Hor - 01677576286', 'Static Duty Police' : 'ASI Joshim Uddin - 01721271250', 'Ansar Sec Comd' : 'Md Sagor Seikh - 01775476714', 'GeoLoc':'https://maps.app.goo.gl/zCf5bFgBKr1Bv6aw8'},
    194: {'Center Name':'Chadra Govt Primary School', 'Loc':'Chadra', 'Number of Rooms':4, 'Voters':'Both', 'Vulnerability':'High', 'Tgt Criminal' : 'Hafizur Rahman' ,'Presiding Officer' : 'Md Yusuf Ali', 'Mbl No':'01719456267', 'Magistrate' : 'A.K.M.Rayhanur Rahman - 01721962812', 'Police Mbl Team' : 5, 'Police Mbl Team In Charge' : 'Inspector Md Mamunur Rashid - 01712910690', 'Police Mbl team 2IC' : 'SI Somir Kumar Hor - 01677576286', 'Static Duty Police' : 'ASI Jakir Hossain - 01711407584', 'Ansar Sec Comd' : 'Sudipto Bissash - 01314658354', 'GeoLoc':'https://goo.gl/maps/YMdKzAvFaSGsw9YP7'},
    195: {'Center Name':'Pachuria Govt Primary School', 'Loc':'Dokkhin Pachuria', 'Number of Rooms':7, 'Voters':'Both', 'Vulnerability':'High', 'Tgt Criminal' : 'Md Alauddin & Ripon Shikdar' ,'Presiding Officer' : 'Shafiq Rahman', 'Mbl No':'01722850109', 'Magistrate' : 'A.K.M.Rayhanur Rahman - 01721962812', 'Police Mbl Team' : 5, 'Police Mbl Team In Charge' : 'Inspector Md Mamunur Rashid - 01712910690', 'Police Mbl team 2IC' : 'SI Somir Kumar Hor - 01677576286', 'Static Duty Police' : 'ASI Abdul Alim - 01736275990', 'Ansar Sec Comd' : 'Md Saddam Seikh - 01741560034', 'GeoLoc':'https://goo.gl/maps/7PjhpLrBQ5vue5RWA'},
    196: {'Center Name':'Dhuljuri High School', 'Loc':'Dhuljuri', 'Number of Rooms':7, 'Voters':'Both', 'Vulnerability':'High', 'Tgt Criminals' : 'Md Arab Ali & Md Farid Mirza', 'Presiding Officer' : 'Shotto Ronjon Ray', 'Mbl No':'01763519075', 'Magistrate' : 'A.K.M.Rayhanur Rahman - 01721962812','Police Mbl Team' : 5, 'Police Mbl Team In Charge' : 'Inspector Md Mamunur Rashid - 01712910690', 'Police Mbl team 2IC' : 'SI Somir Kumar Hor - 01677576286', 'Static Duty Police' : 'Md Amir Hossain - 01816080774', 'Ansar Sec Comd' : 'Md Saiful Islam - 01837914140','GeoLoc':'https://goo.gl/maps/KGav8X8hKHaQiFqu9'},
    197: {'Center Name':'Poshchim Chornarandia Govt Primary School', 'Loc':'Poshchim Chornarandia', 'Number of Rooms':2, 'Voters':'Both', 	'Vulnerability': 'None', 'Presiding Officer' : 'Shubroto Loshkor', 'Mbl No':'01720160372', 'Magistrate' : 'A.K.M.Rayhanur Rahman - 01721962812','Police Mbl Team' : 5, 'Police Mbl Team In Charge' : 'Inspector Md Mamunur Rashid - 01712910690', 'Police Mbl team 2IC' : 'SI Somir Kumar Hor - 01677576286', 'Static Duty Police' : 'ASI Shah Alam - 01718985367', 'Ansar Sec Comd' : 'Md Badshah Molla - 01926547899', 'GeoLoc':'https://maps.app.goo.gl/KdRJuzPiy7qY2ZRG8'}
    }
    while True:
        while True:
            try:
                choice = int(input("Please Enter \n1. To see all polling centers\n2. To search by center number\n"))
                if choice in [1, 2]:
                    break
                else:
                    print("Invalid choice. Please enter 1 or 2.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        if choice==1:
            for center_no,details in comd3_centers.items():
                print(f"Center No : {center_no}")
                for key,value in details.items():
                    print(f"{key} : {value}")
        elif choice==2:
            while True:
                while True:
                    try:
                        center_no = int(input("Please enter the center number:"))
                        if center_no in comd3_centers:
                            break
                        else:
                            print("Center not found. Please try again.")
                    except ValueError:
                        print("Invalid input. Please enter a number.")
                if center_no in comd3_centers:
                    print(f"Center No: {center_no}")
                    for key,value in comd3_centers[center_no].items():
                        print(f"{key} : {value}")
                else:
                        print("Center not found")
                
                search_again = input("\nDo you want to search another center? (yes/no): ").lower()
                if search_again != 'yes':
                    break
        
        go_back = input("\nDo you want to go back to menu? (yes/no): ").lower()
        if go_back != 'yes':
            break

# elif comd == 4:
#     comd4_centers={ 
                   
                   
                   
#                    }

#     while True:
#         while True:
#             try:
#                 choice = int(input("Please Enter \n1. To see all the polling centers \n2. To search by center number\n"))
#                 if choice in [1, 2]:
#                     break
#                 else:
#                     print("Invalid choice. Please enter 1 or 2.")
#             except ValueError:
#                 print("Invalid input. Please enter a number.")
        
#         if choice==1 :
#             for center_no,details in comd4_centers.items():
#                 print(f"Center No : {center_no}")
#                 for key,value in details.items():
#                     print(f"{key} : {value}")
#         elif choice==2 :
#             while True:
#                 while True:
#                     try:
#                         center_no = int(input("Please enter the center no:"))
#                         if center_no in comd4_centers:
#                             break
#                         else:
#                             print("Center not found. Please try again.")
#                     except ValueError:
#                         print("Invalid input. Please enter a number.")
#                 if center_no in comd4_centers:
#                     print(f"Center No : {center_no}")
#                     for key,value in comd4_centers[center_no].items():
#                         print(f"{key} : {value}")
#                 else:
#                         print("Center not found")
                
#                 search_again = input("\nDo you want to search another center? (yes/no): ").lower()
#                 if search_again != 'yes':
#                     break
        
#         go_back = input("\nDo you want to go back to menu? (yes/no): ").lower()
#         if go_back != 'yes':
#             break

# elif comd == 5:
#     comd5_centers={
#                     }
#     while True:
#         while True:
#             try:
#                 choice = int(input("Please enter \n1. To see all the polling centers \n2. To search by center no\n"))
#                 if choice in [1, 2]:
#                     break
#                 else:
#                     print("Invalid choice. Please enter 1 or 2.")
#             except ValueError:
#                 print("Invalid input. Please enter a number.")
        
#         if choice==1:
#             for center_no,details in comd5_centers.items():
#                 print(f"Center No : {center_no}")
#                 for key,value in details.items():
#                     print(f"{key} : {value}")
#         elif choice==2:
#             while True:
#                 while True:
#                     try:
#                         center_no = int(input("Please enter the center no:"))
#                         if center_no in comd5_centers:
#                             break
#                         else:
#                             print("Center not found. Please try again.")
                       
#                     except ValueError:
#                         print("Invalid input. Please enter a number.")
#                 if center_no in comd5_centers:
#                     print(f"Center No : {center_no}")
#                     for key,value in comd5_centers[center_no].items():
#                         print(f"{key} : {value}")
#                 else:
#                         print("Center not found")
                
                # search_again = input("\nDo you want to search another center? (yes/no): ").lower()
                # if search_again != 'yes':
                #     break
        
        go_back = input("\nDo you want to go back to menu? (yes/no): ").lower()
        if go_back != 'yes':
            break