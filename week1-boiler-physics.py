import requests
import time
url = "https://script.google.com/macros/s/AKfycbw2TtqYwh4F-B8CZSmfqRBjkTEcP2dE6HO0IJmWKMSctlRh6ZDvPQLkqWmdcGGOasXgOQ/exec" 
current_temperature = 80
ambient_temperature = 25
heat_loss = 0.5
print("Starting Boiler Simulation")
for t in range(1, 61):  
    if current_temperature > ambient_temperature:
        current_temperature -= heat_loss
    data = {
        "time": t,
        "temperature": current_temperature
    }
    response = requests.post(url, json=data)
    print("Sent to Sheet:", data)
    time.sleep(1)