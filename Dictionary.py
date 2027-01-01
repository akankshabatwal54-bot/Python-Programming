# key : value pairs
info = {
    "name" : "Akanksha",
    "cgpa" : 9.00,
    "subject" : ["DBMS", "ML", "DVA"],
    "PI" : 3.14

}

print(info)

print(info["name"])

print(info.keys())

print(info.values())

print(info.items())

print(info.get("name"))

info.update({
    "city" : "Junnar"
})
print(info)