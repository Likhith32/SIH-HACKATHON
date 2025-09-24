import csv
import time
import requests

# ThingSpeak setup
THINGSPEAK_API_KEY = "OSCHVL2LLQXPHABW"
THINGSPEAK_URL = "https://api.thingspeak.com/update"

# Open your dataset
with open(r"C:\v0-health-monitoring-system-main - Copy\IoT\water_quality.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        try:
            # Extract data from CSV row
            ph = float(row['ph'])
            turbidity = float(row['turbidity'])
            do = float(row['dissolved_oxygen'])
            coliform = float(row['coliform'])

            # Send to ThingSpeak
            payload = {
                'api_key': THINGSPEAK_API_KEY,
                'field1': ph,
                'field2': turbidity,
                'field3': do,
                'field4': coliform
            }
            r = requests.post(THINGSPEAK_URL, params=payload)
            print(f"Uploaded: pH={ph}, Turbidity={turbidity}, DO={do}, Coliform={coliform}")

        except Exception as e:
            print("Error:", e)

        time.sleep(15)  # ThingSpeak allows 1 update every 15 sec
