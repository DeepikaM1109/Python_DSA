import streamlit as st
st.title("Password Checker")
st.write("Check your password strength")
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
        flag="Weak"
    elif(score==3):
        flag="Medium"
    elif(score==4):
        flag="strong"
    elif(score==5):
        flag="Very Strong"
    return score,failedchecks,flag

p=st.text_input("Enter the password",type="password")
if st.button("Analyse Password"):
    if p=="":
        st.warning("Please Enter Password")
    else:
        score,failedchecks,flag=analyze(p)

        st.subheader("Result After Checking")
        st.success(f"Score : {score}/5")
        st.info(f"Flags : {flag}")

        if failedchecks:
            st.error("failed Checks")
            for i in failedchecks:
                st.write(i)
        else:
            st.success("All check Pass")
