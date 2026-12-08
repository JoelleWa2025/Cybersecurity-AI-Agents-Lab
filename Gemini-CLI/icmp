import subprocess

with open("/home/kali2/icmp.log", "w") as log_file:
  try:
    subprocess.run(
        ["tcpdump", "-i", "any", "-n", "-l", "icmp"], stdout=log_file
    )
  except KeyboardInterrupt:
    print("\nStopped. Saved to icmp.log")


