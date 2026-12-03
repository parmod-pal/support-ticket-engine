
from ticket_engine.cleaning import (
    remove_consecutive_duplicate_lines,
)


test_cases = [
    "My payment failed.\nMy payment failed.\nPlease refund my money.",

    "A\nA\nB\nA",

    "Payment failed.\nRefund requested.\nPayment failed.",

    "Payment failed.\nPayment failed.\nPayment failed.",

    "Payment failed.\nRefund requested.",

    "",
]

for index, text in enumerate(test_cases, start=1):

    result = remove_consecutive_duplicate_lines(text)

    print(f"\nTest {index}")
    print("Input: ", repr(text))
    print("Output:", repr(result))
