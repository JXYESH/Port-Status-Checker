import socket

print("=" * 40)
print("      PORT STATUS CHECKER")
print("=" * 40)

host = input("Enter IP address or hostname: ")

while True:
    try:
        port = int(input("Enter port number (1-65535): "))
        if 1 <= port <= 65535:
            break
        print("Port must be between 1 and 65535.")
    except ValueError:
        print("Please enter a valid number.")

print("\nChecking port...")

try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(2)

        if s.connect_ex((host, port)) == 0:
            print(f"\n✅ Port {port} is OPEN on {host}.")
        else:
            print(f"\n❌ Port {port} is CLOSED on {host}.")

except socket.gaierror:
    print("❌ Invalid hostname or IP address.")
except Exception as e:
    print("❌ Error:", e)