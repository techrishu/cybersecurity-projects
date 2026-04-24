import socket

def scan_ports(target, start_port, end_port):
    print(f"\nScanning target: {target}")
    print("Please wait...\n")

    for port in range(start_port, end_port + 1):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)
            
            result = sock.connect_ex((target, port))
            
            if result == 0:
                print(f"Port {port} is OPEN")
            
            sock.close()

        except KeyboardInterrupt:
            print("\nScan stopped by user.")
            break
        except socket.gaierror:
            print("Hostname could not be resolved.")
            break
        except socket.error:
            print("Could not connect to server.")
            break


if __name__ == "__main__":
    print("=== Simple Port Scanner ===")
    
    target = input("Enter target IP or domain: ")
    start_port = int(input("Enter start port: "))
    end_port = int(input("Enter end port: "))

    scan_ports(target, start_port, end_port)