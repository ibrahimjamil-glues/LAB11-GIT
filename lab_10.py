#every task has its own variables - tho they may appear similar but they are isolated to their task

print("\n-------------------------------------------------------------------------")
print("TASK1")
print("-------------------------------------------------------------------------")
print("welcome to CS-117 python lab")
print("programs follow precise instructions")
#given pseudo code:

#START
#INPUT number_of_files
#INPUT average_size_mb
#COMPUTE total_mb = number_of_files * average_size_mb
#COMPUTE total_gb = total_mb / 1024
#OUTPUT total_mb
#OUTPUT total_gb
#END

#converting the given pseudocode into code
number_of_files = int(input("enter the number of files: "))
average_size_in_MB = float(input("enter the average size of files (in MBs) : "))
total_MB = number_of_files * average_size_in_MB
#my prediction TOTAL MBS: 1000 MBs and TOTAL GBs : 0,9 GBs
print("The size of all files in MBs is: ", total_MB)
print("The size of all files in GBs is: ", total_MB / 1024)

print("\n-------------------------------------------------------------------------")
print("TASK2")
print("-------------------------------------------------------------------------")
student_name = "ibrahim"        #string
file_countt = 20                 #int
average_size_in_MBs = 50.0       #float
backup_required = True          #bool

print(student_name)
print(file_countt)
print(average_size_in_MBs)
print(backup_required)

print("\n-------------------------------------------------------------------------")
print("TASK3")
print("-------------------------------------------------------------------------")
name = input("enter your name: ")
print("Welcome, ", name)

file_count = int(input("Enter number of files: "))
#int() is needed here so that the return data type of file_count is integer (which is used for numeric calculations)
#int() is used since count of anything is an integer
average_size_mb = float(input("Enter average file size in MB: "))
#float() uis used here for the very same reason so that the return data type of avg size is decimal (floating number) to bu used for calculations.
#float() is used since the average size of files in any unit is in floatng points
total_mb = file_count * average_size_mb
print("Total storage in MB:", total_mb)

print("\n-------------------------------------------------------------------------")
print("TASK4")
print("-------------------------------------------------------------------------")
student_name = input("enter thy name: ")
files_count = int(input("enter the number of files: "))
average_size_mbs = float(input("enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
#challenge task:
number_of_backup_copies = int(input("enter the number of backups copies: "))

total_mbs = files_count * average_size_mbs
total_GB = total_mbs / 1024
total_megabits = total_mbs * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60
#challenge task:
storage_required_for_backup_copies = number_of_backup_copies * average_size_mbs

print("Student:", student_name)
print("Total storage (MBs):", total_mbs)
print("Approximate total storage (GBs):", total_GB)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
#challenge task
print("storage needed for backup copies: ", storage_required_for_backup_copies)

print("\n-------------------------------------------------------------------------")
print("TASK5")
print("-------------------------------------------------------------------------")

print("FIXING errors in given code")

#name = input("Enter your name: "
#print("Hello", name)
name = input("\nenter your name: ") #syntax error: ender brace was missing
print("Welcome, ", name)

#age = input("Enter your age: ")
#next_age = age + 1
#print(next_age)
age = int(input("\nenter your age: "))  #runtime error: the return value had data type string, it needed to be integer to be performed and arithmetic op on
next_age = age + 1
print("Next age: ", next_age)

#total_mb = 2048
#total_gb = total_mb * 1024
#print(total_gb)
total_Mbs = 2048
total_Gb = total_Mbs / 1024 #logical error: * needed to be replaced by / for proper conversion
print("\nTotal storage in MB:", total_Mbs)






