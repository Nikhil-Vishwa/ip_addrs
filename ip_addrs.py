import platform
import subprocess
import re
import socket


# ---------------------------------------------------------
# Detect IPv4 Address and Subnet Mask
# ---------------------------------------------------------

def get_windows_ip_mask():
    """Get IPv4 address and subnet mask on Windows."""
    output = subprocess.check_output(
        ["ipconfig"],
        text=True,
        encoding="utf-8",
        errors="ignore"
    )

    ip = None
    mask = None

    for line in output.splitlines():
        line = line.strip()

        # Example:
        # IPv4 Address. . . . . . . . . . . : 192.168.1.10
        if "IPv4 Address" in line:
            match = re.search(r"(\d+\.\d+\.\d+\.\d+)", line)
            if match:
                ip = match.group(1)

        # Example:
        # Subnet Mask . . . . . . . . . . . : 255.255.255.0
        elif "Subnet Mask" in line:
            match = re.search(r"(\d+\.\d+\.\d+\.\d+)", line)
            if match:
                mask = match.group(1)

                if ip and not ip.startswith("127."):
                    return ip, mask

    return None, None


def get_linux_ip_mask():
    """Get IPv4 address and subnet mask on Linux."""
    try:
        # Find the interface used for the default route
        route_output = subprocess.check_output(
            ["ip", "route", "get", "1.1.1.1"],
            text=True
        )

        match = re.search(
            r"dev\s+(\S+).*src\s+(\d+\.\d+\.\d+\.\d+)",
            route_output
        )

        if not match:
            return None, None

        interface = match.group(1)
        ip = match.group(2)

        # Get address information for that interface
        addr_output = subprocess.check_output(
            ["ip", "-4", "addr", "show", "dev", interface],
            text=True
        )

        match = re.search(
            r"inet\s+\d+\.\d+\.\d+\.\d+/(\d+)",
            addr_output
        )

        if not match:
            return None, None

        prefix = int(match.group(1))
        mask = prefix_to_mask(prefix)

        return ip, mask

    except (subprocess.CalledProcessError, FileNotFoundError):
        return None, None


def get_macos_ip_mask():
    """Get IPv4 address and subnet mask on macOS."""
    try:
        # Get the interface used for the default route
        route_output = subprocess.check_output(
            ["route", "get", "default"],
            text=True
        )

        match = re.search(r"interface:\s*(\S+)", route_output)

        if not match:
            return None, None

        interface = match.group(1)

        # Get interface details
        output = subprocess.check_output(
            ["ifconfig", interface],
            text=True
        )

        ip_match = re.search(
            r"inet\s+(\d+\.\d+\.\d+\.\d+).*netmask\s+0x([0-9a-fA-F]+)",
            output
        )

        if not ip_match:
            return None, None

        ip = ip_match.group(1)
        hex_mask = ip_match.group(2)

        # Convert hexadecimal subnet mask to decimal
        mask_value = int(hex_mask, 16)

        mask = ".".join(
            str((mask_value >> shift) & 255)
            for shift in (24, 16, 8, 0)
        )

        return ip, mask

    except (subprocess.CalledProcessError, FileNotFoundError):
        return None, None


def prefix_to_mask(prefix):
    """Convert CIDR prefix to dotted decimal subnet mask."""
    mask = (0xffffffff << (32 - prefix)) & 0xffffffff

    return ".".join(
        str((mask >> shift) & 255)
        for shift in (24, 16, 8, 0)
    )


def detect_ip_and_mask():
    """Automatically detect IP address and subnet mask."""
    system = platform.system()

    print("Operating System :", system)
    print("Detecting network information...")

    if system == "Windows":
        return get_windows_ip_mask()

    elif system == "Linux":
        return get_linux_ip_mask()

    elif system == "Darwin":
        return get_macos_ip_mask()

    else:
        return None, None


# ---------------------------------------------------------
# Convert Decimal IP to Binary
# ---------------------------------------------------------

def to_binary(ip):
    return [format(int(octet), '08b') for octet in ip.split(".")]


# ---------------------------------------------------------
# Detect IP Address and Subnet Mask
# ---------------------------------------------------------

ip, mask = detect_ip_and_mask()


# If automatic detection fails, allow manual input
if ip is None or mask is None:
    print("\nCould not automatically detect IP address/subnet mask.")
    print("Please enter them manually.")

    ip = input("Enter IP Address : ")
    mask = input("Enter Subnet Mask : ")


print("\nDetected/Entered IP Address :", ip)
print("Detected/Entered Subnet Mask:", mask)


# ---------------------------------------------------------
# Convert to Binary
# ---------------------------------------------------------

ip_bin = to_binary(ip)
mask_bin = to_binary(mask)


print("\nBinary IP Address:")
print(".".join(ip_bin))

print("\nBinary Subnet Mask:")
print(".".join(mask_bin))


# ---------------------------------------------------------
# AND Operation - Network Address
# ---------------------------------------------------------

network = []

for i in range(4):
    network.append(
        int(ip_bin[i], 2) & int(mask_bin[i], 2)
    )

network_bin = [format(x, '08b') for x in network]


print("\nNetwork Address (IP AND Subnet Mask):")
print("Binary :", ".".join(network_bin))
print("Decimal:", ".".join(map(str, network)))


# ---------------------------------------------------------
# NOT Operation - Subnet Mask
# ---------------------------------------------------------

not_mask = []

for i in range(4):
    not_mask.append(
        ~int(mask_bin[i], 2) & 255
    )

not_mask_bin = [format(x, '08b') for x in not_mask]


print("\nNOT Subnet Mask:")
print("Binary :", ".".join(not_mask_bin))
print("Decimal:", ".".join(map(str, not_mask)))


# ---------------------------------------------------------
# OR Operation - Broadcast Address
# ---------------------------------------------------------

broadcast = []

for i in range(4):
    broadcast.append(
        network[i] | not_mask[i]
    )

broadcast_bin = [format(x, '08b') for x in broadcast]


print("\nBroadcast Address (Network OR NOT Mask):")
print("Binary :", ".".join(broadcast_bin))
print("Decimal:", ".".join(map(str, broadcast)))


# ---------------------------------------------------------
# Final Result
# ---------------------------------------------------------

print("\n" + "=" * 50)
print("FINAL NETWORK INFORMATION")
print("=" * 50)

print("IP Address      :", ip)
print("Subnet Mask     :", mask)
print("Network Address :", ".".join(map(str, network)))
print("Broadcast Address:", ".".join(map(str, broadcast)))
print("=" * 50)