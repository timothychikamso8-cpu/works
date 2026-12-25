import json
from datetime import datetime

data = {
    "id" : 101,
    "title" : "port scan detected",
    "report": "null",
    "tags" : ["network","urgent","nigeria"],
    "source" : {"name" : "vortex_sensor", "country" : "nigeria"}
}

with open("list.json","w") as f:
    rooks = json.dumps(data ,"\n")

with open("list.json"):
    for d in data:
        result = json.loads(f)

print(result)