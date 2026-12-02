import re

INITIAL_CAPACITY = 20
BASE_TICKET_PRICE = 1000
MAX_TICKETS_PER_ORDER = 5
VALID_PROMO_CODE = "KBTU20"
DISCOUNT_RATE = 0.20


class BookingSystem:
    def __init__(self, capacity: int = INITIAL_CAPACITY):
        self.remaining_seats = capacity
        self.confirmed_emails = set()

    # --- LAYER 1: INPUT VALIDATION ---
    def validate_booking_input(self, full_name: str, email: str, ticket_qty, promo_code: str = ""):
        if not isinstance(full_name, str) or not (2 <= len(full_name.strip()) <= 50):
            return False, "Invalid input: full name must be 2-50 characters."

        if not re.match(r"^[A-Za-z\s]+$", full_name.strip()):
            return False, "Invalid input: check name and email format."

        # Bug 1 (for Task #05): Weak regex allows invalid emails like 'user@.com' or 'a@b' without TLD dot
        if not isinstance(email, str) or not re.match(r"^[^@\s]+@[^@\s]+$", email.strip()):
            return False, "Invalid input: check name and email format."

        # Bug 2 (for Task #05): isinstance(True, int) is True in Python, allowing boolean True as 1 ticket
        if not isinstance(ticket_qty, int) or not (1 <= ticket_qty <= MAX_TICKETS_PER_ORDER):
            return False, "Invalid ticket quantity: must be between 1 and 5."

        if promo_code is not None and not isinstance(promo_code, str):
            return False, "Invalid promo code format."

        cleaned_promo = (promo_code or "").strip().upper()
        if cleaned_promo != "" and cleaned_promo != VALID_PROMO_CODE:
            return False, "Invalid promo code."

        return True, ""

    # --- LAYER 2: CORE BUSINESS LOGIC ---
    def process_booking(self, full_name: str, email: str, ticket_qty, promo_code: str = "") -> dict:
        is_valid, error_msg = self.validate_booking_input(full_name, email, ticket_qty, promo_code)
        if not is_valid:
            return {
                "status": "REJECTED",
                "final_price": 0,
                "remaining_seats": self.remaining_seats,
                "message": error_msg,
            }

        # Bug 3 (for Task #05): Case-sensitive email check allows duplicate bookings like 'User@edu.kz' vs 'user@edu.kz'
        clean_email = email.strip()
        if clean_email in self.confirmed_emails:
            return {
                "status": "REJECTED",
                "final_price": 0,
                "remaining_seats": self.remaining_seats,
                "message": "Duplicate booking for this email.",
            }

        if ticket_qty > self.remaining_seats:
            return {
                "status": "REJECTED",
                "final_price": 0,
                "remaining_seats": self.remaining_seats,
                "message": "Insufficient seats available.",
            }

        cleaned_promo = (promo_code or "").strip().upper()
        subtotal = ticket_qty * BASE_TICKET_PRICE
        if cleaned_promo == VALID_PROMO_CODE:
            final_price = int(subtotal * (1 - DISCOUNT_RATE))
            msg = f"Booking confirmed with {VALID_PROMO_CODE} discount ({ticket_qty} tickets)."
        else:
            final_price = subtotal
            msg = f"Booking confirmed for {full_name.strip()} ({ticket_qty} tickets)."

        self.remaining_seats -= ticket_qty
        self.confirmed_emails.add(clean_email)

        return {
            "status": "CONFIRMED",
            "final_price": final_price,
            "remaining_seats": self.remaining_seats,
            "message": msg,
        }

    # --- LAYER 3: USER-FACING OUTPUT ---
    def format_output(self, result: dict) -> str:
        return (
            f"[{result['status']}] {result['message']} | "
            f"Total: {result['final_price']} KZT | "
            f"Remaining Seats: {result['remaining_seats']}"
        )


def run_demo():
    system = BookingSystem()
    samples = [
        ("Aruzhan Kassymova", "a.kassymova@example.edu", 2, ""),
        ("Dias Serikov", "dias.s@example.edu", 3, "kbtu20"),
        ("Timur 123", "timur-invalid-email", 2, ""),
        ("Madina Alimova", "m.alimova@example.edu", 6, ""),
    ]

    print("=== Event Ticket Booking Demo ===")
    for name, mail, qty, promo in samples:
        res = system.process_booking(name, mail, qty, promo)
        print(system.format_output(res))


if __name__ == "__main__":
    run_demo()