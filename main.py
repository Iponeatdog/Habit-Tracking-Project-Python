import requests
from datetime import datetime
import os

USERNAME = os.environ.get("USERNAME")
TOKEN = os.environ.get("TOKEN")
GRAPH_ID = os.environ.get("GRAPH_ID")

pixela_endpoint = "https://pixe.la/v1/users"

user_params = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes",
}

# response = requests.post(url=pixela_endpoint, json=user_params)
# print(response.status_code)
# print(response.text)

graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"

graph_config = {
    "id": GRAPH_ID,
    "name": "Coding Graph",
    "unit": "min",
    "type": "int",
    "color": "sora"
}

headers = {
    "X-USER-TOKEN": TOKEN,
}

# response = requests.post(url=graph_endpoint, json=graph_config, headers=headers)
# print(response.status_code)
# print(response.text)

pixel_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}"

today = datetime.now()
# today = datetime(year=2026, month=6, day=2)

# Add a pixel
pixel_config = {
    "date": today.strftime("%Y%m%d"),
    "quantity": input("How many minutes did you code today?: "),
}
response = requests.post(url=pixel_endpoint, json=pixel_config, headers=headers)
print(response.status_code)
print(response.text)

#Update a pixel
update_pixel_endpoint = f"{pixel_endpoint}/{today.strftime("%Y%m%d")}"
update_config = {
    "quantity": "120"
}
# response = requests.put(url=update_pixel_endpoint, json=update_config, headers=headers)
# print(response.status_code)
# print(response.text)


# Delete a pixel
# response = requests.delete(url=update_pixel_endpoint, headers=headers)
# print(response.status_code)
# print(response.text)
