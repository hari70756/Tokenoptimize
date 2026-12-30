#flow:
#store monthly cost, target and high cost limit.
#compre the monthly cost with the limits.
#print the correct cost message 
monthly_cost = 18000
target = 20000
high_limit = 50000

if monthly_cost > high_limit:
    print("very high")
elif monthly_cost > target and monthly_cost <= high_limit:
    print("over the target")
else:
    print("within the target")    