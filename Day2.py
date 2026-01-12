print("Today we are going to learn Creating lists, Accessing elements, Adding data, Basic analysis")
print("So the first is how we Create Lists? So A list is a collection of multiple values stored in one variable. In data analysis, a list is like a column of data.")
#Example
sales = [12000, 45000, 80000, 150000, 30000]
#print(sales)
#Indexing: Indexing is basically used for fetching values from the list. If you want to fetch multiple values you have to use ":" in it.
#For indexing the values we give the command to the code is
print(sales[0])   # first value
print(sales[-1])  # last value
print(sales[0:5]) # for fetching multiple values

# For Fetching length, max value, min value, or average. And these are the built-in Python functions
sales = [12000, 45000, 80000, 150000, 30000,]
print("Total records:", len(sales)) # Len function is used for length of the list
print("Max sale:", max(sales)) # Max function is used for find maximum value from the list
print("Min sale:", min(sales)) # Min function is used for find minimum value from the list
print("Average sale:", sum(sales) / len(sales)) # Average function is used for find Average value from the list

# Let's move on to the Loop. So what is Loop?
#A loop repeats an action for every value in a list.
#Data analysts use loops to scan rows one by one.
for sale in sales:
    print(sale)
# or you can use n on the place of sale
for n in sales:
    print(n)
# Now combine it with conditions
for n in sales:
    if n > 30000:
        print("High sale:", n )
    elif n <= 30000:
        print("Low sale:", n )
else:
    print("No more sales")

#INDEX + range()
#Definition: range() helps you loop using positions (index) instead of values. It Used when row position matters (time series, duplicates).
#It simply means the elements present inside in your list. It can provide at which place your element is present. It always starts counting from 0.
for i in range(len(sales)):
    print("Index:", i, "Value:", sales[i])
#Advantages:
#Comparing rows
#Finding duplicates
#Time-series analysis

#List Comprehension (MODERN & JOB-READY)
# Cleaner way to filter data (used a lot in Pandas logic). In easy way List comprehension is a short and modern way to filter data.
high_sales = [x for x in sales if x > 50000]
print(high_sales) #Used same as loop but it is used for cleaner
print([x for x in [1, 2, 3, 4] if x % 2 == 0])
#Example
#For Fun
#for x in [1, 2, 3, 4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]:
 #   if x % 2 == 0:
  #      print("Even")
   # else:
    #    print("Odd")


