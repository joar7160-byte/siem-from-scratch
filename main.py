"""
1. R eading the file
2. extracting the ip, event type, timestamp, error and success logs
3. saving the output to a csv/xlsx file
4. sending an email with the file attached
"""
import re, pprint
import pandas as pd
from datetime import datetime

logfile = open("logfile.log", "r")
pattern = r"((25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)"
listOfLogs = []
listOfTimeStamps = []
listOfEventTypes = []
for log in logfile:
    ipAddress = re.search(pattern, log)
    listOfLogs.append(ipAddress.group())

    timeStamp = re.search(r"\[(.*?)\]", log)
    dateFixed = datetime.strptime(timeStamp.group(), "[%d/%b/%Y:%H:%M:%S %z]")
    formatted = dateFixed.strftime("%-m/%d/%Y, %H:%M:%S")
    listOfTimeStamps.append(formatted)

    detectEvent = re.search(r'\(GET|POST|PUT|DELETE)', log)
    eventType = detectEvent.group()
    listOfEventTypes.append(eventType)
df = pd.DataFrame(columns = ['IP Address', 'Timestamp', 'Event Type'])
df["IP Address"] = listOfLogs
df["Timestamp"] = listOfTimeStamps
df["Event Type"] = listOfEventTypes

pprint.pprint(df)
