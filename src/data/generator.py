import csv
import random
import os

def generate_network_traffic(rows=1000):
    filename = "datasets/network_traffic.csv"
    os.makedirs("datasets", exist_ok=True)
    
    protocols = ['tcp', 'udp', 'icmp']
    labels = [0]*900 + [1]*100 
    random.shuffle(labels)
    
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['duration', 'protocol', 'src_bytes', 'dst_bytes', 'label'])
        for i in range(rows):
            proto = random.choice(protocols)
            label = labels[i]
            s_bytes = random.randint(100, 5000) if label == 0 else random.randint(5000, 50000)
            writer.writerow([random.uniform(0.1, 10.0), proto, s_bytes, s_bytes//2, label])
    print(f"Generated {filename}")

if __name__ == "__main__":
    generate_network_traffic()
