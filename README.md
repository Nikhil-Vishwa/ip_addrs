# IPv4 Network Information Detector

A Python utility that automatically detects the system's **IPv4 address and subnet mask** and calculates the corresponding **network address** and **broadcast address** using binary operations.

The program supports **Windows, Linux, and macOS** and provides a manual-input fallback if automatic network detection fails.

## Features

* 🌐 Automatically detects the local IPv4 address
* 🎭 Automatically detects the subnet mask
* 💻 Supports:

  * Windows
  * Linux
  * macOS
* 🔢 Converts IPv4 addresses and subnet masks to binary
* 🧮 Calculates the network address using **IP AND Subnet Mask**
* 🔄 Calculates the NOT operation of the subnet mask
* 📡 Calculates the broadcast address using **Network OR NOT Mask**
* ✍️ Allows manual IP address and subnet mask input when automatic detection fails
* 📋 Displays results in both binary and decimal formats

## How It Works

The program performs the following operations:

### 1. Detect IP Address and Subnet Mask

The program identifies the operating system and uses the appropriate method:

* **Windows:** `ipconfig`
* **Linux:** `ip route` and `ip addr`
* **macOS:** `route` and `ifconfig`

### 2. Convert to Binary

Each IPv4 octet is converted into an 8-bit binary value.

Example:

```text
IP Address:
192.168.1.10

Binary:
11000000.10101000.00000001.00001010
```

### 3. Calculate Network Address

The network address is calculated using a bitwise AND operation:

```text
IP Address    AND
Subnet Mask   =
Network Address
```

For example:

```text
IP:       192.168.1.10
Mask:     255.255.255.0

Network:  192.168.1.0
```

### 4. Calculate NOT Subnet Mask

The program performs a bitwise NOT operation on each subnet-mask octet.

For:

```text
255.255.255.0
```

The result is:

```text
0.0.0.255
```

### 5. Calculate Broadcast Address

The broadcast address is calculated using:

```text
Network Address OR NOT Subnet Mask
```

For example:

```text
Network:      192.168.1.0
NOT Mask:     0.0.0.255

Broadcast:    192.168.1.255
```

## Requirements

* Python **3.7 or later**
* No external Python packages are required.

The Linux version requires the `ip` command, while the macOS version uses standard `route` and `ifconfig` utilities.

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/ipv4-network-detector.git
```

Navigate to the project directory:

```bash
cd ipv4-network-detector
```

## Usage

Run the Python script:

```bash
python network_info.py
```

On some systems, you may need:

```bash
python3 network_info.py
```

The program will attempt to detect the IP address and subnet mask automatically.

Example:

```text
Operating System : Linux
Detecting network information...

Detected/Entered IP Address : 192.168.1.10
Detected/Entered Subnet Mask: 255.255.255.0
```

## Example Output

```text
Binary IP Address:
11000000.10101000.00000001.00001010

Binary Subnet Mask:
11111111.11111111.11111111.00000000

Network Address (IP AND Subnet Mask):
Binary : 11000000.10101000.00000001.00000000
Decimal: 192.168.1.0

NOT Subnet Mask:
Binary : 00000000.00000000.00000000.11111111
Decimal: 0.0.0.255

Broadcast Address (Network OR NOT Mask):
Binary : 11000000.10101000.00000001.11111111
Decimal: 192.168.1.255

==================================================
FINAL NETWORK INFORMATION
==================================================
IP Address      : 192.168.1.10
Subnet Mask     : 255.255.255.0
Network Address : 192.168.1.0
Broadcast Address: 192.168.1.255
==================================================
```

## Manual Input

If automatic detection fails, the program asks for the IP address and subnet mask:

```text
Could not automatically detect IP address/subnet mask.
Please enter them manually.

Enter IP Address : 192.168.1.10
Enter Subnet Mask : 255.255.255.0
```

## Project Structure

```text
ipv4-network-detector/
│
├── ip_addrs.py
└── README.md
```

## Concepts Demonstrated

This project is useful for learning and demonstrating:

* IPv4 addressing
* Subnet masks
* CIDR concepts
* Binary representation of IP addresses
* Bitwise AND operations
* Bitwise NOT operations
* Bitwise OR operations
* Network address calculation
* Broadcast address calculation
* Cross-platform Python programming
* System command execution with `subprocess`

## Network Address Calculation

The fundamental calculation used by the program is:

```text
Network Address = IP Address AND Subnet Mask
```

The broadcast address is calculated as:

```text
Broadcast Address = Network Address OR NOT(Subnet Mask)
```

These operations demonstrate how IPv4 subnetting works at the binary level.

## Limitations

* The program currently works with **IPv4** addresses only.
* It assumes the detected address is the desired network interface.
* Network-interface detection depends on operating-system commands being available.
* The program does not currently calculate usable host ranges or the number of hosts.
* The subnet mask should be entered in dotted-decimal notation when using manual input.

## Future Improvements

Possible improvements include:

* [ ] Add IPv6 support
* [ ] Add CIDR notation support such as `/24`
* [ ] Display usable host range
* [ ] Calculate the number of usable hosts
* [ ] Validate IP addresses and subnet masks
* [ ] Support multiple network interfaces
* [ ] Add a graphical user interface
* [ ] Add command-line arguments
* [ ] Add automated tests
* [ ] Improve network-interface selection

## License

This project is open source and available under the **MIT License**.

## Author

**Your Name**

If you found this project useful, consider giving the repository a ⭐ on GitHub!
