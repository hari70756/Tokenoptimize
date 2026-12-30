logged_in_user = "Harikumar99"
profile_owner = "Harikumar99"

if logged_in_user == profile_owner:
    print("edit profile")
else:
    print("view profile")    

    #using ternary operator

button_text = "edit Profile" if logged_in_user == profile_owner else "View Profile"
print(button_text)