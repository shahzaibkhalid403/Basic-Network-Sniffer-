import tkinter as tk
from tkinter import scrolledtext
from scapy.all import sniff
import threading

sniffing = False

# Packet processing
def process_packet(packet):
    if not sniffing:
        return

    output = "\n--- Packet Captured ---\n"

    if packet.haslayer("IP"):
        output += f"Source IP: {packet['IP'].src}\n"
        output += f"Destination IP: {packet['IP'].dst}\n"

    if packet.haslayer("TCP"):
        output += "Protocol: TCP\n"
    elif packet.haslayer("UDP"):
        output += "Protocol: UDP\n"
    else:
        output += "Protocol: Other\n"

    output += packet.summary() + "\n"

    text_area.insert(tk.END, output)
    text_area.see(tk.END)

# Start sniffing
def start_sniffing():
    global sniffing
    sniffing = True
    text_area.insert(tk.END, "[+] Sniffing Started...\n")
    sniff(prn=process_packet, store=False)

# Stop sniffing
def stop_sniffing():
    global sniffing
    sniffing = False
    text_area.insert(tk.END, "[!] Sniffing Stopped...\n")

# Threading
def start_thread():
    thread = threading.Thread(target=start_sniffing)
    thread.daemon = True
    thread.start()

# Clear output
def clear_output():
    text_area.delete(1.0, tk.END)

# GUI Design
root = tk.Tk()
root.title("Network Sniffer Tool - CodeAlpha")
root.geometry("750x500")
root.configure(bg="#1e1e1e")

title = tk.Label(root, text="Network Sniffer (GUI)", font=("Arial", 16, "bold"), fg="white", bg="#1e1e1e")
title.pack(pady=10)

# Buttons
frame = tk.Frame(root, bg="#1e1e1e")
frame.pack()

start_btn = tk.Button(frame, text="Start Sniffing", bg="#00cc99", width=15, command=start_thread)
start_btn.grid(row=0, column=0, padx=10, pady=10)

stop_btn = tk.Button(frame, text="Stop Sniffing", bg="#ff4d4d", width=15, command=stop_sniffing)
stop_btn.grid(row=0, column=1, padx=10, pady=10)

clear_btn = tk.Button(frame, text="Clear", bg="#3399ff", width=15, command=clear_output)
clear_btn.grid(row=0, column=2, padx=10, pady=10)

# Output box
text_area = scrolledtext.ScrolledText(root, width=90, height=20, bg="black", fg="lime")
text_area.pack(pady=10)

root.mainloop()
