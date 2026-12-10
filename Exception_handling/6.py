import threading
class Patient:
    def __init__(self,Pid,pname,dname): 
        self.Pid = Pid
        self.pname = pname
        self.dname = dname
    def registration(self): 
        print("\nPatient Registration")
        print("Patient ID : ",self.Pid)
        print("Patient name : ",self.pname)
        print("Disease name : ",self.dname)
    def consultation(self):  
        print("\nPatient consultation")
        print("Patient name : ",self.pname)
        print("Disease name : ",self.dname)
        print("Consultation Status : In Progress")
        print("Consultation completed successfully")
try: 
    Pid = input("Enter Patient ID : ")
    if not Pid.isdigit():
        raise ValueError("Patient ID should be numeric")
        
    pname = input("Enter Patient Name : ")
    if pname == "":
        raise ValueError("Patient Name should not be empty")
    
    dname = input("Enter Disease Name : ")
    if dname == "":
        raise ValueError("Disease Name should not be empty")
    P = Patient(Pid,pname,dname)

    t1 = threading.Thread(target = P.registration) 
    t2 = threading.Thread(target = P.consultation)
    
    # Start threads 1
    t1.start()
    t1.join()

    # Start threads 2
    t2.start()
    t2.join()
except ValueError as e:
    print("Error:", e)

except Exception as e:
    print("Unexpected Error:", e)