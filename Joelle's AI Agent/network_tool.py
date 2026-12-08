
import subprocess
import ipaddress
import shlex

from langchain_core.tools import tool


@tool
def kali_hping_test(target_ip: str):
    """
    Open a new Kali terminal and perform a controlled
    ICMP connectivity test against an authorized private
    lab IP address.
    """

    # Validate IP address
    try:
        ip = ipaddress.ip_address(target_ip)
    except ValueError:
        return "Error: Invalid IP address."

    # Allow private lab addresses only
    if not ip.is_private:
        return "Error: Only private lab addresses are allowed."

    # Build ICMP test command
    command = [
        "sudo",
        "hping3",
        "-1",
        "-V",
        str("target_ip_address_here")
    ]

    # Build terminal command
    shell_command = (
        shlex.join(command)
        + "; echo"
        + "; echo 'Test completed.'"
        + "; exec zsh"
    )

    # Open new Kali XFCE terminal
    try:
        subprocess.Popen([
            "xfce4-terminal",
            "--disable-server",
            "--command",
            f"zsh -c {shlex.quote(shell_command)}"
        ])

        return f"ICMP connectivity test started for {ip}."

    except FileNotFoundError:
        return "Error: xfce4-terminal or zsh was not found."

    except Exception as e:
       return f"Error launching terminal: {e}"
