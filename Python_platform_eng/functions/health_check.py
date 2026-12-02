def check_applications_status(app):
   
    if app == "running":
        return True
       
    else:
        return False

result = check_applications_status("running1")

if result:
    print("Application is running.")
else:
    print("Application is not running.")