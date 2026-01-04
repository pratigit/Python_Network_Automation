devices = ["R1", "R2", "R3"]

for device in devices:
    print("Connecting to", device)

# example 2
interfaces = ["Gig0/0", "Gig0/1", "Gig0/2"]

for intf in interfaces:
    print("Checking interface:", intf)
    # for Loop with Dictionary
    devices = {
    "R1": "10.0.0.1",
    "R2": "10.0.0.2",
    "R3": "10.0.0.3"
}

for device, ip in devices.items():
    print(device, "IP is", ip)
    
   
