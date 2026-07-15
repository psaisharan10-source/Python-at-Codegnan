import csv
# with open("test.csv", 'w') as file:
#     #creating writer object
#     writer = csv.writer(file)
#     writer.writerow(['Name', 'contact'])
#     writer.writerows([["sai", "789894655",],
#                        ["sharan", 794645684]])


## reading content from csv file
with open("test.csv", 'r', newline="") as file:
    #creating writer object
    reader = csv.reader(file)
    print(reader)
    for row in reader:
        print(row)
   