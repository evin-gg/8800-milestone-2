
from dbsetup import Database
from connection import Connection

from scapy.all import PcapReader, IP, TCP, UDP, ICMP, DNS # type: ignore
from search import build_graph, find_longest_path

# global
ip_collection = set()
connection_list = []

# read and store info from packets -> database
def process_packet(p: PcapReader, db: Database):

    for packet in p:
        
        
        src_ip = None
        dst_ip = None
        protocol = None
        ttl = None

        timestamp = None
        pkt_len = None
        
        src_port = None
        dst_port = None
        flags = None

        icmp_type = None
        icmp_code = None
        icmp_id = None
        icmp_seq = None
        icmp_checksum = None

        if not packet.haslayer(IP):
            continue


        if packet.haslayer(IP):
            src_ip = packet[IP].src
            dst_ip = packet[IP].dst
            protocol = packet[IP].proto
            ttl = packet[IP].ttl 

            timestamp = float(packet.time)
            pkt_len = len(packet)

        if packet.haslayer(TCP):
            src_port = packet[TCP].sport
            dst_port = packet[TCP].dport
            flags = str(packet[TCP].flags)

        if packet.haslayer(ICMP):
            icmp_type = packet[ICMP].type
            icmp_code = packet[ICMP].code
            icmp_id = packet[ICMP].id
            icmp_seq = packet[ICMP].seq
            icmp_checksum = packet[ICMP].chksum

        if packet.haslayer(UDP):
            src_port = packet[UDP].sport
            dst_port = packet[UDP].dport

        conn = Connection(
            src_ip,
            dst_ip,
            protocol,
            src_port,
            dst_port,
            timestamp,
            flags,
            pkt_len,
            ttl,
            icmp_type,
            icmp_code,
            icmp_id,
            icmp_seq,
            icmp_checksum
        )

        print("[INSERT] ", packet.summary())
        db.add_connection(conn)
    return 0
    
def main():

    #db setup
    db = Database()
    

    # read it in
    reader: PcapReader = PcapReader("data/icmp.pcap")
    print("[SYSTEM] Running")

    # put pcaps into database
    flag = process_packet(reader, db)

    
    # input("[SYSTEM] Query Database in another terminal")
    conns = db.get_connections()

    db = Database()

    print("Database Connections:")

    for connection in conns:
        print(connection)


    graph = build_graph(conns)

    print("Initialized Graph:")
    print(graph)


    path = find_longest_path(graph)


    print("\n\nLongest communication path:")
    print(" -> ".join(path))

    # end program
    print("\n[SYSTEM] Closing Program")
    reader.close()
    db.clear_db()
    db.close()


if __name__ == "__main__":
    main()

