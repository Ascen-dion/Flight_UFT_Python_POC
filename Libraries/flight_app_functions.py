from uft import *
import time

def FlightLogin(data_dict):
    print(f"    -> Executing FlightLogin for user: {data_dict.get('Username')}")
    
    # Notice how this mirrors VBScript syntax, but in Python!
    if Window("OpenText MyFlight Sample").Exist(10):
        Window("OpenText MyFlight Sample").WpfEdit("agentName").Set(data_dict.get("Username"))
        
        # We still use the WPF workaround: Set directly triggers data-binding
        Window("OpenText MyFlight Sample").WpfEdit("password").Set(data_dict.get("Password"))
        
        # Brief pause to allow the UI to catch up
        time.sleep(0.5)
        
        Window("OpenText MyFlight Sample").WpfButton("OK").Click()
        time.sleep(2)
    else:
        raise Exception("Flight application did not launch.")

def SearchFlight(data_dict):
    print(f"    -> Searching flight from {data_dict.get('FromCity')} to {data_dict.get('ToCity')}")
    # Add your search logic here mapped to your .tsr objects
    pass