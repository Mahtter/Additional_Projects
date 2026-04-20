while True:
    varOne = int(input("Input your lucky number! "))
    multip = int(input("Input your multiple! "))

    ininOne = varOne 


    Factors = []


    if ininOne%multip == 0 :
        
            print(str(multip) + " is a multiple of " + str(varOne))
            for i in range(1, ininOne + 1):
                if ininOne % i == 0 :
                    Factors.append(i)
                
            print(str(Factors))
                    

                    

                
            specificFactor = int(input("what factor do you want? "))
            otherFactor = varOne / specificFactor

            print (str(specificFactor) + " * " + str(otherFactor) + " = " + str(varOne))

    else:
            
            print(str(varOne) + " is not a multiple of " + str(multip))


    print("Thank you for using this factoring calculator!")
          
    exitOne = input("Would you like to exit? y/n ")

    if exitOne =="y":
        break
    else:
        pass  
