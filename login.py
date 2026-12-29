#store the username, password and login attempts 
#check whether login attempts reached five 
#check whether username and password are correct 
saved_username = "Harikumar99"
saved_password = "Test123"
login_attempts = 2
max_attempts = 5
entered_username = "Harikumar99"
entered_password = "Wrong123"

if login_attempts >= max_attempts:
    print("wait for 30 minutes")
elif saved_username == entered_username and saved_password == entered_password:
    print("view Dashboard") 
else :
    print("please check the username or password which you have entered")      