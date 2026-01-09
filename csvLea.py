import csv 

def read_csv(file_path):
    with open(file_path,'r') as cf:
        reader = csv.reader(cf)

        for row in reader:
            print(row)

def write_csv(file_path):
    with open(file_path,'w',newline='') as cf:
        writer = csv.writer(cf)
        writer.writerow(['Name','Salary','Bonus'])
        writer.writerow(['Arpit',30000,5000])
        writer.writerow(['Aryan',50000,5000.0])
        writer.writerow(['Yudi',60000,6000.0])
        writer.writerow(['Ankit',70000,7000.0])

if __name__ == "__main__":
    write_csv("output.csv")
    read_csv("output.csv")
    