from datetime import datetime

dob1 = datetime.strptime("22/05/2004", "%d/%m/%Y")
dob2 = datetime.strptime("28/12/2004", "%d/%m/%Y")

if dob1 < dob2:
    print("Person with DOB 22/05/2004 was born earlier")
else:
    print("Person with DOB 28/12/2004 was born earlier")