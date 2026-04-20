
def has_min_length(p):
    min_len=8
    if len(p)>min_len:
        return True
def has_lower(p):
    has_lower=any(i.islower() for i in p)
    return has_lower
def has_upper(p):
    has_upper=any(i.isupper() for i in p)
    return has_upper
def has_digit(p):
    has_digit=any(i.isdigit() for i in p)
    return has_digit
def has_special_char(p, specials="!@#$%^&*"):
    return any(i in specials for i in p)

def analyze(p):
    
    score=0
    failedchecks=[]
    if has_min_length(p):
        score+=1
    else:
        failedchecks.append("Minimum length 8")
    if has_lower(p):
        score+=1
    else:
        failedchecks.append("Lowercase")
        
    if has_upper(p):
        score+=1
    else:
        failedchecks.append("Uppercase")
    if has_digit(p):
        score+=1
    else:
        failedchecks.append("Digit")
    if has_special_char(p):
        score+=1  
    else:
        failedchecks.append("Special Character")

    if(score<=2):
        print("Strength=Weak")
        print("Score=",score)
    elif(score==3):
        print("Strength=Medium")
        print("Score=",score)
    elif(score==4):
        print("Strength=Strong")
        print("Score=",score)
    elif(score==5):
        print("Strength=VeryStrong")
        print("Score=",score)
    print(failedchecks)
    return[score,failedchecks]

p=input("Enter Password :")

analyze(p)


    
    