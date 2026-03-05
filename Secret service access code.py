num1 = 15093394343382223558264094
num2 = 43521094800224203394676022

def Access():
    num3 = int(input("Enter the first code number\n"))
    if num3 == num1:
        num4 = int(input("Enter the second code number\n"))
        if num4 == num2:
            print("Access granted")
        else:
            print("Access denied")
    else:
        print("Access denied")
        
Access()
