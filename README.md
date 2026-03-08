# MAC Address Changer (Python)

This script is used to change the MAC address of a Linux system using the `ifconfig` tool.

## Usage

To run the script, use the following command:

```bash
sudo python3 mac-changer.py -i eth0 -m 02:11:22:33:44:55
```

## Command Explanation

- **sudo** – The script requires root privileges to modify the MAC address.
- **python3** – Runs the script using Python 3.
- **mac-changer.py** – The name of the script (you can rename it if you want).
- **-i** or **--interface** – Specifies the network interface whose MAC address will be changed.
- **-m** or **--newmac** – Specifies the new MAC address you want to assign.

## Example

```bash
sudo python3 mac-changer.py -i eth0 -m 02:11:22:33:44:55
```

This command will change the MAC address of **eth0** to **02:11:22:33:44:55**.
