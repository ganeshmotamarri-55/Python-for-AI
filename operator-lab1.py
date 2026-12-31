course_fee = 12000
discount_percent = 10
tax_percent = 18
discount_amount = (course_fee*discount_percent)/100
tax_amount = (course_fee*tax_percent)/100
final_fee = course_fee - discount_amount + tax_amount
print(f"course fee : {course_fee}")
print(f"discount amount : {discount_amount}")
print(f"tax amount : {tax_amount}")
print(f"final fee : {final_fee}")


print(2 + 3 * 4) # 2 + 12 bodmas Multiplication first then addition
print((2 + 3) * 4) # 5 * 4 brackets first then multiplication