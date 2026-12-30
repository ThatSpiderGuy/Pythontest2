def calcadd(a,b):
    return a+b
def calcsub(a,b):
    return a-b
def calcmulti(a,b):
    return a*b
def calcdivi(a,b):
    return a+b



def calcstart():
    print("Hello!, What would you like to calculate?")
    calctype=int(input("Pick what to calculate, 1=Add, 2=Subtract, 3=Multiply, 4=Divide"))
    if calctype==1:
     try:
        a=float(input("Enter num1"))
        b=float(input("Enter num2"))
        print(calcadd(a,b))
     except TypeError:
        print("Invalid response, Try again")
     except:
        print("Unknown error")

    elif calctype==2:
      try:
         a=float(input("Enter num1"))
         b=float(input("Enter num2"))
         print(calcsub(a,b))
      except TypeError:
         print("Invalid response, Try again")
      except:
         print("Unknown error")

    elif calctype==3:
      try:
         a=float(input("Enter num1"))
         b=float(input("Enter num2"))
         print(calcmulti(a,b))
      except TypeError:
         print("Invalid response, Try again")
      except:
         print("Unknown error")

    elif calctype==4:
      try:
         a=float(input("Enter num1"))
         b=float(input("Enter num2"))
         print(calcdivi(a,b))
      except TypeError:
         print("Invalid response, Try again")
      except ZeroDivisionError:
         print("Zero Division Error")
      except:
         print("Unknown error")



calcstart()