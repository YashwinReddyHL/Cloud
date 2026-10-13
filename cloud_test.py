cloud_1 = {
    "name": "Cloud 1",
    "I P Address": "10.10.10.2",
    "Status": "Online",
    "RAM": 12,
}
cloud_2 = {
    "name": "Cloud 2",
    "I P Address": "10.10.10.3",
    "Status": "Online",
    "RAM": 12,
}
ind = -1
servers = [cloud_1, cloud_2]
server = input("ENTER YOUR SERVER NAME: ")
server = server.lower()

def display_server(argument):
    i=servers[argument]           
    print(f"{i["name"]} - {i["I P Address"]} - {i["Status"]} - {i["RAM"]} GB RAM")

for i in range(0, len(servers)):
    if server in servers[i]["name"].lower():
        ind = i
        break


if ind != -1:
    display_server(i)
else:
    print("The server which was searched could not be found")
