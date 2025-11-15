#ask the user to enter marks per subject
Math=float(input("Enter the marks of Math:"))
Physics=float(input("Enter the marks of Physics:"))
Chemistry=float(input("Enter the marks of Chemistry:"))
Biology=float(input("Enter the marks of Biology:"))
Geography=float(input("Enter the marks of Geography:"))
#calculate the total marks
total=Math+Physics+Chemistry+Biology+Geography
#calculate the average score
avg=total/5
#convert the avg to percentage
percentage_avg=avg/100 *100
#display the average score and percentage
print(f"The average score is:{percentage_avg}%")