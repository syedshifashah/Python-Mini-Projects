name=input("Enter student's name:")
s1=float(input("Enter marks in English:"))
s2=float(input("Enter marks in Math:"))
s3=float(input("Enter marks in Science:"))
s4=float(input("Enter marks in Computer:"))
s5=float(input("Enter marks in Statistics:"))
total=s1+s2+s3+s4+s5
percentage=(total/500)*100
print(f"Student Name: {name}")
print(f"Total Marks: {total}")
print(f"Percentage: {percentage:.2f}%")