import sqlite3
from connection import Connection

class Database:
    def __init__(self):
        self.conn = sqlite3.connect("network.db")

        self.conn.execute("PRAGMA foreign_keys = ON")

        self.create_ip_table()
        self.create_connection_table()
        self.create_indexes()

        print("[SYSTEM] Created database and table")

    def create_connection_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS connections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,

            src_ip_id INTEGER NOT NULL,
            dst_ip_id INTEGER NOT NULL,
            protocol TEXT NOT NULL,

            src_port INTEGER,
            dst_port INTEGER,

            timestamp TEXT NOT NULL,

            pkt_len INTEGER NOT NULL,
            ip_ttl INTEGER,

            -- TCP
            tcp_flags TEXT,

            -- ICMP
            icmp_type INTEGER,
            icmp_code INTEGER,
            icmp_id INTEGER,
            icmp_seq INTEGER,
            icmp_checksum INTEGER,


            FOREIGN KEY (src_ip_id) REFERENCES ips(id),
            FOREIGN KEY (dst_ip_id) REFERENCES ips(id)
        );
        """

        self.conn.execute(query)
        self.conn.commit()

    def create_ip_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS ips (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ip_address TEXT NOT NULL UNIQUE
        );
        """

        self.conn.execute(query)
        self.conn.commit()

    def create_indexes(self):
        queries = [
            """
            CREATE INDEX IF NOT EXISTS idx_connections_src
            ON connections(src_ip_id);
            """,
            """
            CREATE INDEX IF NOT EXISTS idx_connections_dst
            ON connections(dst_ip_id);
            """,
            """
            CREATE INDEX IF NOT EXISTS idx_connections_timestamp
            ON connections(timestamp);
            """
        ]

        for q in queries:
            self.conn.execute(q)

        self.conn.commit()

    def clear_db(self):
        queries = [
            """
            DROP TABLE IF EXISTS connections
            """,

            """
            DROP TABLE IF EXISTS ips
            """
        ]

        for q in queries:
            self.conn.execute(q)

        self.conn.commit()

    def close(self):
        self.conn.close()

    def create_ip(self, ip):
        cursor = self.conn.cursor()

        # Insert IP if it doesn't already exist
        cursor.execute(
            "INSERT OR IGNORE INTO ips (ip_address) VALUES (?)",
            (ip,)
        )

        # Retrieve its ID
        result = self.conn.execute(
            "SELECT id FROM ips WHERE ip_address = ?",
            (ip,)
        ).fetchone()

        return result[0]

    def add_connection(self, c: Connection):

        src_id = self.create_ip(c.src_ip)
        dst_id = self.create_ip(c.dst_ip)

        query = """
        INSERT INTO connections (
            src_ip_id,
            dst_ip_id,
            protocol,
            src_port,
            dst_port,
            timestamp,
            
            pkt_len,
            ip_ttl,

            -- TCP
            tcp_flags,

            -- ICMP
            icmp_type,
            icmp_code,
            icmp_id,
            icmp_seq,
            icmp_checksum
        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """

        self.conn.execute(query, (
            src_id,
            dst_id,
            c.protocol,
            c.src_port,
            c.dst_port,
            c.timestamp,
            
            c.pkt_len,
            c.ip_ttl,

            c.tcp_flags,

            c.icmp_type,
            c.icmp_code,
            c.icmp_id,
            c.icmp_seq,
            c.icmp_checksum,
        ))

        self.conn.commit()

    def get_connections(self):
        query = """
            SELECT src.ip_address, dst.ip_address, c.timestamp
            FROM connections c
            JOIN ips src ON c.src_ip_id = src.id
            JOIN ips dst ON c.dst_ip_id = dst.id
            ORDER BY c.timestamp ASC;
        """

        return self.conn.execute(query).fetchall()