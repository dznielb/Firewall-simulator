services = {
    20: "FTP",
    21: "FTP",
    80: "HTTP",
    443: "HTTPS",
    1433: "MSSQL"
}

allowed_ports = [80, 443]


def check_port(port):
    if port in allowed_ports:
        allocation = "Port is allowed"
        return allocation
    else:
        allocation = "Port is not allowed"
        return allocation


def allow_port(user_port, allowed_ports):
    if user_port not in allowed_ports:
        allowed_ports.append(user_port)
    return allowed_ports


def disallow_port(user_port, allowed_ports):
    if user_port in allowed_ports:
        allowed_ports.remove(user_port)
    return allowed_ports


while True:
    print("Hello what would you like to do")
    print("1. Check a port")
    print("2. Allow a port")
    print("3. Disallow a port")
    print("4. Exit")

    user_answer = input("what option would you like to use?: ")

    if user_answer == "1":
        user_port = int(input("what port would you like to check?: "))
        print(check_port(user_port))

    elif user_answer == "2":
        user_port = int(input("what port would you like to allow?: "))
        print(allow_port(user_port, allowed_ports))

    elif user_answer == "3":
        user_port = int(input("what port would you like to disallow?: "))
        print(disallow_port(user_port, allowed_ports))

    elif user_answer == "4":
        break

    else:
        print("Invalid option")
