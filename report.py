def generate_report():
    report = open("final_report.txt", "w")

    report.write("==== AutoPentest Report ====\n\n")

    # Nmap
    try:
        with open("nmap.txt") as f:
            report.write("Nmap Results:\n")
            report.write(f.read())
    except:
        report.write("No Nmap results\n")

    # Nikto
    try:
        with open("nikto.txt") as f:
            report.write("\nNikto Results:\n")
            report.write(f.read())
    except:
        report.write("No Nikto results\n")

    # Metasploit
    try:
        with open("metasploit.txt") as f:
            report.write("\nMetasploit Results:\n")
            report.write(f.read())
    except:
        report.write("No Metasploit results\n")

    report.close()
    print("[+] Final report ready!")

if __name__ == "__main__":
    generate_report()
