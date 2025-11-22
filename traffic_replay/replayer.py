from scapy.all import rdpcap, send

def replay_pcap(file_path):
    packets = rdpcap(file_path)
    for pkt in packets:
        send(pkt, verbose=False)