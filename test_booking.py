import unittest
from booking import BookingSystem


class TestBookingSystem(unittest.TestCase):
    def test_acceptance_and_mitigations(self):
        system = BookingSystem()

        # AC-1: Standard booking
        r1 = system.process_booking("Aruzhan Kassymova", "a.kassymova@example.edu", 2, "")
        self.assertEqual(r1["status"], "CONFIRMED")
        self.assertEqual(r1["final_price"], 2000)
        self.assertEqual(r1["remaining_seats"], 18)

        # AC-2: Promo discount (Strategy pattern)
        r2 = system.process_booking("Dias Serikov", "dias.s@example.edu", 5, "kbtu20")
        self.assertEqual(r2["status"], "CONFIRMED")
        self.assertEqual(r2["final_price"], 4000)
        self.assertEqual(r2["remaining_seats"], 13)

        # AC-3: Invalid inputs
        r3 = system.process_booking("Timur 123", "timur-invalid-email", 2, "")
        self.assertEqual(r3["status"], "REJECTED")

        # Mitigation R-01: Boolean quantity rejected
        r4 = system.process_booking("Ali Nur", "ali@example.edu", True, "")
        self.assertEqual(r4["status"], "REJECTED")

        # Mitigation R-02: Case-insensitive duplicate email rejected
        r5 = system.process_booking("Aruzhan Dup", "A.KASSYMOVA@EXAMPLE.EDU", 1, "")
        self.assertEqual(r5["status"], "REJECTED")
        self.assertEqual(r5["message"], "Duplicate booking for this email.")


if __name__ == "__main__":
    unittest.main()
