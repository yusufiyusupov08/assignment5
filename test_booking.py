from v1_initial import BookingSystem

system = BookingSystem()  # Стартовый лимит: 20 мест

test_cases = [
    ("TC-01", "Aruzhan Kassymova", "a.kassymova@example.edu", 2, ""),
    ("TC-02", "Dias Serikov", "dias.s@example.edu", 5, "KBTU20"),
    ("TC-03", "Alina Nurlanova", "alina.n@example.edu", 1, "kbtu20"),
    ("TC-04", "Timur 123", "timur-invalid-email", 2, ""),
    ("TC-05", "Madina Alimova", "m.alimova@example.edu", 6, ""),
    ("TC-06", "Nurlan Bekov", "n.bekov@example.edu", 3, "SALE50"),
    ("TC-07", "Aruzhan Duplicate", "a.kassymova@example.edu", 2, ""),
    ("TC-08", "Sanzhar Tolegen", "sanzhar.t@example.edu", 15, ""),
]

print("=== Task #04: Common Test Suite Execution ===")
for tc_id, name, mail, qty, promo in test_cases:
    res = system.process_booking(name, mail, qty, promo)
    print(f"{tc_id} -> {system.format_output(res)}")