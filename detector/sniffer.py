from scapy.all import sniff  

def handle(pkt):
    print(pkt.summary())

sniff(iface="eth0", prn=handle, store=False)