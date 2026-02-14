c=int(input("celsius= "))    #Temparature Converter(Celsius to Fahrenhit)
f=(c*9/5)+32
print("Farenheit="+str(f))


a=int(input("Age= "))          #convertion of Age to months
m=(a*12)
print(f"Age in months= {m}")


w=int(input("weight= "))        #BMI Calculator(simple version)
h=float(input("Height= "))
bmi=float(w)/(h*h)
print("BMI=",round(bmi,2))


r=int(input("Rupees= "))           #Convertion from Rupees to Dollars(1 Dollar =83 rupees)
print("Your Entered Rupees is",r,"Rupees into dollars $ is") 
d=r/83
print(f"Dollars= {(round(d, 1))} $")
print("After convertion of rupees ",r,"into dollar is ",round(d,1),"$")


a=int(input("Marks= "))    #classroom Average.
b=int(input("Marks= "))
c=int(input("Marks= "))
d=int(input("Marks= "))
avg =(a + b + c + d) / 4
print("Average= ",avg)