import sys
import requests 
import base64
import json

from typing import List
from typing import Any
# awslinux2023dev 127.0.0.1 BANKDEMO stop
# awslinux2023dev 127.0.0.1 BANKDEMO start
escwa = sys.argv[1]     # Host or EC2 instance where Directory Server is (MFDS)
ds = sys.argv[2]     # Host or EC2 instance where Directory Server is (MFDS)
region = sys.argv[3] # The ES region where you want to stop the Standard SEPs
op = sys.argv[4]

sess = requests.Session()

# Logon ES Administration
url = "http://" + escwa + ":10086/logon"
headers = {
            'accept':'application/json',
	        'Content-Type' : 'application/json',
	        'X-Requested-With' : 'XMLHttpRequest',
	        'Origin' : "http://" + escwa + ":10086",
			'Cookie':'ESAdmin-Cookie=z'
	      }

bodyData = {"mfUser": "SYSAD", "mfPassword": "Sysad!"}
response = sess.post(url, headers=headers, json=bodyData)

# Logon to ESMAC
esadminCookie = response.cookies['ESAdmin-Cookie']

url = "http://" + escwa + ":10086/native/v1/control/" + ds + "/86/logon"

headers = {
            'accept':'application/json',
	        'Content-Type' : 'application/json',
	        'X-Requested-With' : 'XMLHttpRequest',
	        'Origin' : "http://" + escwa + ":10086",
			'Cookie' : "ESAdmin-Cookie=" + esadminCookie
	      }
bodyData = {"mfUser": "SYSAD", "mfPassword":"Sysad!","mfUseSession": "true" }
response = sess.post(url, headers=headers, json=bodyData)

if op == "start":
    data = {"mfUser": "SYSAD", "mfPassword":"Sysad!","mfUseSession": "true","mfStartMode": "cold"}

if op == "stop":
    data = {"mfUser": "SYSAD", "mfPassword":"Sysad!","mfForceStop": "false"}

uri = "http://" + escwa + ":10086/native/v1/regions/" + ds + "/86/" + region + "/" + op
response = requests.post(uri, headers=headers, json=data)

print(response.status_code)
print("Finished")
