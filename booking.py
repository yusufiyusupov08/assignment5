import re

INITIAL_CAPACITY = 20
BASE_TICKET_PRICE = 1000
MAX_TICKETS_PER_ORDER = 5
VALID_PROMO_CODE = "KBTU20"
DISCOUNT_RATE = 0.20


# --- STRATEGY PATTERN FOR PRICING (Task #03) ---
class PricingStrategy:
    def calculate(self, quantity: int, base_price: int) -> int:
        raise NotImplementedError


class StandardPricingStrategy(PricingStrategy):
    def calculate(self, quantity: int, base_price: int) -> int:
        return quantity * base_price


class PromoDiscountStrategy(PricingStrategy):
    def __init__(self, discount_rate: float = DISCOUNT_RATE):
        self.discount_rate = discount_rate

    def calculate(self, quantity: int, base_price: int) -> int:
        return int(quantity * base_price * (1 - self.discount_rate))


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

        if not isinstance(email, str) or not re.match(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$", email.strip()):
            return False, "Invalid input: check name and email format."

        # Mitigation R-01: Reject bool explicitly since isinstance(True, int) is True
        if isinstance(ticket_qty, bool) or not isinstance(ticket_qty, int) or not (1 <= ticket_qty <= MAX_TICKETS_PER_ORDER):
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

        # Mitigation R-02: Normalize email case to prevent duplicate bypass
        clean_email = email.strip().lower()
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
        if cleaned_promo == VALID_PROMO_CODE:
            strategy = PromoDiscountStrategy(DISCOUNT_RATE)
            msg = f"Booking confirmed with {VALID_PROMO_CODE} discount ({ticket_qty} tickets)."
        else:
            strategy = StandardPricingStrategy()
            msg = f"Booking confirmed for {full_name.strip()} ({ticket_qty} tickets)."

        final_price = strategy.calculate(ticket_qty, BASE_TICKET_PRICE)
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
