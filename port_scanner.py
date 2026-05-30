import socket #python's socket library

def scan_port(target, port):
    try:
        # Create a socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # creates a new network socket
        sock.settimeout(1)

        # Try to connect to the target and port
        result = sock.connect_ex((target, port)) #trying to connect to this IP address on this port

        if result == 0:
            print(f"Port {port}: OPEN")
        else:
            print(f"Port {port}: CLOSED")

        sock.close()

    except socket.gaierror:
        print("Hostname could not be resolved.")
    except socket.error:
        print("Could not connect to server.")


def main():
    target = input("Enter target IP address: ")

    print("\nScanning common ports...\n")

    common_ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3306, 5432, 8080]

    for port in common_ports:
        scan_port(target, port)


if __name__ == "__main__":
    main()