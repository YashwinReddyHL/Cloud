cloud_1={
    "name":"Cloud 1",
    "I P Address":"10.10.10.2",
    "Status":"Online",
    "RAM":12,
}
cloud_2={
    "name":"Cloud 2",
    "I P Address":"10.10.10.3",
    "Status":"Online",
    "RAM":12,
}
servers=[cloud_1,cloud_2]
def display_server(argument):
    i=servers[argument-1]           
    print(f"{i["name"]} - {i["I P Address"]} - {i["Status"]} - {i["RAM"]} GB RAM")
        
while True:

    print("===== SERVER CODE =====")
    print("Server(Cloud 1) = 1")
    print("Server(Cloud 2) = 2")
    server = int(input("PLEASE ENTER THE SERVER NAME YOU WANT TO KNOW THE DETAILS:"))
    # server = server.lower()
    display_server(server)
    
    if server == 1 or server == 2:
        break
    