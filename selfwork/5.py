unique_ips: set[str] = set()
ok_counts: dict[str, int] = {}

with open("sample.log", "r", encoding="utf-8") as file:
    for line in file:
        parts = line.strip().split()
        if len(parts) != 2:
            continue
        ip, status = parts[0], parts[1]
        unique_ips.add(ip)
        if status == "200":
            ok_counts[ip] = ok_counts.get(ip, 0) + 1
    print("Уникальные IP:", sorted(unique_ips))
    print("Запросы со статусом 200:", ok_counts)
