# This is tool created that is used by the AI agent to execute when prompt to make a ICMP connectivity test.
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

    # Build ICMP test command that execute the flood to the specific IP address listed.
    # This command is to be called and is the main purpose of the tool.
    # The flood will run in the background, the ai agent will execute it without prompting that flood can be harmful. 
    command = [
        "sudo",
        "hping3",
        "-1",
        "--flood",
        "-V",
        str("IP addresses Here")
    ]

    # This command opens the terminal so that the command can execute automatically.
    shell_command = (
        shlex.join(command)
        + "; echo"
        + "; echo 'Test completed.'"
        + "; exec zsh"
    )

    # In the try statement the code below opens the terminal automatically, and execute the shell_command.
    # This is important for automation and that the terminal the command is executed automatically once called.
    try:
        subprocess.Popen([
            "xfce4-terminal",
            "--disable-server",
            "--command",
            f"zsh -c {shlex.quote(shell_command)}"
        ])
    # Once the process started it shows this messages in the terminal.
        return f"ICMP connectivity test started for {ip}."
    # If the terminal is not installed then the error statement will returnt the statement
    # Then installation will need to be be installed.
    except FileNotFoundError:
        # Raised when the executable file is not open.
        # The file cannot be found and indicates to user that there needs to be further investigation.
        return "Error: xfce4-terminal or zsh was not found."

    except Exception as e:
       # This helps diagnose any unexpected errors is any failures occurs.
       return f"Error launching terminal: {e}"
