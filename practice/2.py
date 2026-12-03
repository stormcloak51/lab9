def get_unique_sorted_ips(ips: list[str]) -> list[str]:
    unique_ips = set(ips)
    return sorted(unique_ips, key=lambda ip: tuple(map(int, ip.split("."))))


ips = [
    "192.168.1.1",
    "10.0.0.5",
    "192.168.1.1",
    "172.16.0.1",
    "10.0.0.5",
    "8.8.8.8",
]
print("Уникальные IP:")
for addr in get_unique_sorted_ips(ips):
    print(addr)
