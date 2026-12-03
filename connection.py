# connection object
class Connection:
    def __init__(self, 
                 src_ip, 
                 dst_ip, 
                 protocol, 
                 src_port, 
                 dst_port, 
                 timestamp, 
                 tcp_flags, 
                 pkt_len, 
                 ip_ttl,
                 icmp_type,
                 icmp_code,
                 icmp_id,
                 icmp_seq,
                 icmp_checksum):
    
        #IP Layer
        self.src_ip = src_ip
        self.dst_ip = dst_ip
        self.protocol = protocol
        self.ip_ttl = ip_ttl
        self.timestamp = timestamp
        self.pkt_len = pkt_len

        #TCP/UDP Layer
        self.src_port = src_port
        self.dst_port = dst_port
        self.tcp_flags = tcp_flags

        #ICMP Layer
        self.icmp_type = icmp_type
        self.icmp_code = icmp_code
        self.icmp_id = icmp_id
        self.icmp_seq = icmp_seq
        self.icmp_checksum = icmp_checksum