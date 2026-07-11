import numpy as np
from typing import List, Dict

class FeatureExtractor:
    def __init__(self):
        self.feature_names = [
            "duration", "proto_icmp", "proto_tcp", "proto_udp",
            "src_bytes", "dst_bytes", "land", "wrong_fragment",
            "urgent", "hot", "num_failed_logins", "logged_in",
            "num_compromised", "root_shell", "su_attempted",
            "num_root", "num_file_creations", "num_shells",
            "num_access_files", "num_outbound_cmds", "is_host_login",
            "is_guest_login"
        ]

    def extract_network_features(self, packet_info: Dict) -> np.ndarray:
        features = [
            packet_info.get('duration', 0),
            1 if packet_info.get('protocol') == 'icmp' else 0,
            1 if packet_info.get('protocol') == 'tcp' else 0,
            1 if packet_info.get('protocol') == 'udp' else 0,
            packet_info.get('src_bytes', 0),
            packet_info.get('dst_bytes', 0),
            packet_info.get('land', 0),
            packet_info.get('wrong_fragment', 0),
            packet_info.get('urgent', 0),
            packet_info.get('hot', 0),
            packet_info.get('failed_logins', 0),
            1 if packet_info.get('logged_in', False) else 0,
            packet_info.get('compromised', 0),
            1 if packet_info.get('root_shell', False) else 0,
            1 if packet_info.get('su_attempted', False) else 0,
            packet_info.get('num_root', 0),
            packet_info.get('file_creations', 0),
            packet_info.get('shells', 0),
            packet_info.get('access_files', 0),
            packet_info.get('outbound_cmds', 0),
            1 if packet_info.get('host_login', False) else 0,
            1 if packet_info.get('guest_login', False) else 0
        ]
        return np.array(features).reshape(1, -1)

    def extract_log_features(self, log_entry: str) -> np.ndarray:
        features = [
            len(log_entry),
            log_entry.count('error'),
            log_entry.count('fail'),
            log_entry.count('root'),
            log_entry.count('admin'),
            1 if 'sudo' in log_entry else 0,
            1 if 'ssh' in log_entry else 0,
            1 if 'firewall' in log_entry else 0,
        ]
        return np.array(features).reshape(1, -1)
