import main
global passwordcorrect
def passwordvalidation():
    if main.passwordentry == "password": 
     global passwordcorrect
     passwordcorrect = True
    else: passwordcorrect = False