data=[]
print("welcome to the data analyzer and transformer program")

while(True):
    print(''' Select an option:
            1. Input data
            2. Diaplay data summary
            3. Calculate factorial
            4. Filter data by threshold
            5. Sort data
            6. Display database statistics
            7. Exit program''')
    userchoice=int(input("enter your choice:"))

    if(userchoice==1):
        data = list(map(int, input("enter number seprated by space:").split()))
        print("data added successfully!")

    elif(userchoice==2):
        print("total elements:", len(data))
        print("minimum value:", min(data))
        print("maximum value:", max(data))
        print("sum of values:", sum(data))
        print("average value:", sum(data)/len(data)) 

    elif(userchoice==3):
        def factorial(n):
            if n==0: 
                return 1
            return n * factorial(n-1)

        n= int(input("enter number:"))
        print("factorial:", factorial(n))

    elif(userchoice==4):
        threshold=int(input("enter threshold:"))
        result =list(filter(lambda x:x >= threshold, data))  
        print("filtered data:", result)

    elif(userchoice==5):
        print("choose sorting options: ")
        print("1. ascending order")
        print("2. descending order")

        choice=int(input("enter your choice:"))

        if choice==1:
            data.sort() 
            print("sorted data in ascending order:", data)

        elif choice==2: 
            data.sort(reverse=True)
            print(" sorted data in descending order:",data)

        else:print("invalid choice!")     


    elif(userchoice==6):
        print("dataset statistics: ")
        print("minimum value:", min(data))
        print("maximum value:", max(data))
        print("sum of values:", sum(data))
        print("average value:", sum(data)/len(data)) 

    elif(userchoice==7):
        print("thank you for using the data analyzer and transformer program. goodbye!")
        break
    else:
        print("invalid choice!")




      


