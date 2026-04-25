import nmap
from scapy.all import sniff, IP, TCP, UDP
import smtplib
from flask import Flask, jsonify

# Flask web server
app = Flask(__name__)

# Define trusted hosts
TRUSTED_HOSTS = ['192.168.1.1', '192.168.1.2']
BLACKLISTED_PORTS = [21, 22, 3389, 445]

# Initialize Nmap scanner
nm = nmap.PortScanner()

# Scan network for open ports
def scan_network(target_ip):
    print(f"Scanning {target_ip} for open ports...")
    nm.scan(target_ip, arguments='-p 1-65535 --open')
    threats = []
    
    for host in nm.all_hosts():
        for proto in nm[host].all_protocols():
            ports = nm[host][proto].keys()
            for port in ports:
                if port in BLACKLISTED_PORTS:
                    threat_msg = f"Threat detected: {host} has open port {port}"
                    print(threat_msg)
                    threats.append(threat_msg)
                    alert_admin(threat_msg)
    
    return threats

# Packet sniffing and filtering
def packet_callback(packet):
    if IP in packet:
        src_ip = packet[IP].src
        dest_ip = packet[IP].dst
        protocol = 'TCP' if TCP in packet else 'UDP' if UDP in packet else 'Other'
        
        print(f"Packet Detected - From: {src_ip} To: {dest_ip} Protocol: {protocol}")

        if src_ip not in TRUSTED_HOSTS:
            alert_admin(f"Unauthorized Message from {src_ip} to {dest_ip} using {protocol}")

# Alert admin via email
def alert_admin(message):
    sender = "your-email@gmail.com"
    receiver = "admin-email@gmail.com"
    password = "your-email-password"

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, receiver, f"Subject: ALERT!\n\n{message}")
        server.quit()
        print("Alert sent to admin!")
    except Exception as e:
        print(f"Failed to send alert: {e}")

# Web API to view scanned threats
@app.route('/scan', methods=['GET'])
def scan():
    threats = scan_network('192.168.1.0/24')
    return jsonify({"threats": threats})

# Start the Flask server
if __name__ == '__main__':
    print("Starting MCP Server...")
    scan_network('192.168.1.0/24')
    sniff(prn=packet_callback, store=False)
    app.run(host="0.0.0.0", port=5000)
