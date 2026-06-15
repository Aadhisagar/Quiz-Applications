print("                                                           Welcome To Computer Quiz!                                                ")
correct=0
wrong=0
while True:
    run=input("Enter the yes/no :")
    if run=="yes":

        print(f"Q1:capital of india is_____________")
        print(f"a)New Delhi  (b)Kashmir    (c)Chennai   (d)Madurai")
        print()
        Ans=input("Enter the answer")
        if Ans=="a":
            correct+=1
            print("your Answer is correct")
        else:
            wrong+=1
            print("Your Answer is wrong")
        print(f"Q2:India's largest city of population")
        print(f"(a)Mumbai  (b)Delhi   (c)Chennai     (d)pune")
        print()
        Ans=input("Enter the answer")
        if Ans=="a":
            correct+=1
            print("your Answer is correct")
        else:
            wrong+=1
            print("Your Answer is wrong")
        print(f"Q3 Which state has largest literacy rate?")
        print(f"(a)Goa    (b)Kerala     (c)Mizoram     (d)Manipur")
        print()
        Ans=input("Enter the answer")
        if Ans=="b":
            correct+=1
            print("your Answer is correct")
        else:
            wrong+=1
            print("Your Answer is wrong")
        print(f"Q4:Which riverbank is goa located?")
        print(f"(a)Ganga    (b)Gomati  (c)Mandovi      (d)Sabarmati")
        print()
        Ans=input("Enter the answer")
        if Ans=="c":
            correct+=1
            print("your Answer is correct")
        else:
            wrong+=1
            print("Your Answer is wrong")
        print(f"Q5:Which state in india is largest producer of Soyabean?")
        print("(a)Assam     (b)Bihar      (c)Madhya Pradesh   (d)Maharastra")
        print()
        Ans=input("Enter the answer")
        if Ans=="c":
            correct+=1
            print("your Answer is correct")
        else:
            wrong+=1
            print("Your Answer is wrong")
        print()
        print("After the completion of 5 questions display the following")

        Total=correct+wrong
        print(f"Total Questions:{Total}")
        print(f"Correct answer:{correct}")
        print(f"Wrong answer :{wrong}")
    elif run=="no":
        print("The Quiz is the end ")
        break
    else:
        print("Their is have invaild input please check yes or no")

