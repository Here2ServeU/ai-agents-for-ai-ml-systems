"""What could go wrong with each key ring?"""
RISKY = {"send_email", "delete_files", "pay"}
for name, keys in [("big key ring", {"read_page", "send_email", "delete_files", "pay"}), ("small key ring", {"read_page", "send_email"})]:
    print(f"{name:15} can do {len(keys)} things. Risky ones: {', '.join(sorted(keys & RISKY))}")
