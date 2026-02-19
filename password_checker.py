# /c:/Users/BARRY ABDOULAYE/Ck/password_checker.py

def check_password():
    password = input("Enter your password: ")
    if len(password) < 8:
        print("Weak")
    else:
        print("Strong")
        
if __name__ == "__main__":
    check_password()