

# PERSONAL EXPANSE TRACKER


print(80*"=")
print(20*" ", "PERSONAL EXPANSE TRACKER",20*" " )
print(80*"=")

operation="""

1. Add Expanse
2. View All Expanses
3.View Summary
4.EXit

"""
print(operation)
print(80*"=")

#choice=input("Enter your choice(1-6):")

list1=[] # list of amount,category,description,date
a_list=[] #  amount_list
cat_list=[] # category_list 
dt_list=[] # date_list
def add_expanse():
        loop=int(input("enter howmany times do you want to enter expanses:"))
        for i in range(loop):
                amount=int(input("Emter amount ($):"))
                category=input("Enter category (Food/Transport/Shopping/Health/Other):")
                description=input("Enter Discription:")
                date=input("Enter date (YYYY-MM-DD):")
                list=[amount,category,description,date]
                list1.append(list) # append all elements from list --> list1
                a_list.append(amount)
                dt_list.append(date)
                print(f" Added  ecpanses {list[0]} ! {list[1]} ! {list[2]} ! {list[3]}")
                

def view_all_expanse():
        print(20*"-","All Expanses",20*"-")
        print()
        print("+",10*"-","+",10*"-","+",16*"-","+",10*"-","+")
        print("! Amount     ! Category   ! Description      ! Date       ! ")
        print("+",10*"-","+",10*"-","+",16*"-","+",10*"-","+")

        for l in list1:
                print(f"! ${l[0]}        ! {l[1]}     ! {l[2]}         ! {l[3]} !")
        print("+",10*"-","+",10*"-","+",16*"-","+",10*"-","+")
        print()
        t=0
        for a in a_list:
               t+=a
        print(f"Total: ${t}")
gst=0        
def view_summery():
        global gst

        print(20*"-","SUMMARY BY CATEGORY",20*"-")

               
        for l in list1:
               amount = l[0]  # index 0 is the amount
               category = l[1] # index 1 is the category
    
              # Store it as a new small list: [category, amount]
               cat_list.append([category, amount])
        t=0       
        for a in a_list:
                 t+=a
                 
        gst= (t*4)/100   
        print("+",10*"-","+",10*"-","+")    
        print("!  Category  !  Total     ! ")
        print("+",10*"-","+",10*"-","+") 
              # 3. Print the output line by line
        for item in cat_list:
             print(f"! {item[0]}     ! ${item[1]}       ! ")      
        print("+",10*"-","+",10*"-","+")
        print("Gst of all Expanses:",gst)

def exit():
       print(20*"-","EXIT",20*"-")

def menu():
        while True:
                choice=input("Enter your choice(1-4):")
                if choice=="1":
                   add_expanse()
                elif choice=="2":
                   view_all_expanse()
                elif choice=="3":
                       view_summery() 
                elif choice=="4":
                       exit()
                else:       
                       break
                

menu()


