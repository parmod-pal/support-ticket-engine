import unittest

from ticket_engine.cleaning import normalize_text
from ticket_engine.cleaning import (
    decode_html_entities,
    remove_html_tags,
    remove_consecutive_duplicate_lines,
)
from ticket_engine.models import Ticket
from ticket_engine.cleaning import clean_ticket

class TestNormalizeText(unittest.TestCase):
    def test_normal_text(self):
        result = normalize_text(" MY PAYMENT FAILED ")
        self.assertEqual(
            result,
            "my payment failed"
        )
    
    def test_whitespace_only(self):
        result = normalize_text(" ")
        self.assertEqual(
            result, 
            ""
        )
    
    def test_multiple_spaces_tabs_and_newlines(self):
        result = normalize_text(
            "MY   PAYMENT\tFAILED\nPLEASE HELP"
        )

        self.assertEqual(
            result,
            "my payment failed please help",
        )
    
    def test_non_string_input(self):
        with self.assertRaises(TypeError):
            normalize_text(123)

class TestDecodeHtmlEntities(unittest.TestCase):

    def test_decode_ampersand(self):
        self.assertEqual(
            decode_html_entities("Payment &amp; Refund"),
            "Payment & Refund",
        )

    def test_decode_numeric_entity(self):
        self.assertEqual(
            decode_html_entities("Price: &#8377;500"),
            "Price: ₹500",
        )


class TestRemoveHtmlTags(unittest.TestCase):

    def test_remove_basic_tags(self):
        self.assertEqual(
            remove_html_tags("<p>Hello <b>Customer</b></p>"),
            "Hello Customer ",
        )

    def test_preserve_text_between_paragraphs(self):
        result = remove_html_tags(
            "<p>Payment failed</p><p>Please help</p>"
        )

        self.assertEqual(
            result,
            "Payment failed Please help ",
        )


class TestRemoveDuplicateLines(unittest.TestCase):

    def test_remove_consecutive_duplicate_lines(self):
        result = remove_consecutive_duplicate_lines(
            "Payment failed\nPayment failed\nPlease help"
        )

        self.assertEqual(
            result,
            "Payment failed\nPlease help",
        )

    def test_preserve_non_consecutive_duplicates(self):
        result = remove_consecutive_duplicate_lines(
            "Payment failed\nDelivery delayed\nPayment failed"
        )

        self.assertEqual(
            result,
            "Payment failed\nDelivery delayed\nPayment failed",
        )

class TestCleanTicket(unittest.TestCase):

    def test_complete_cleaning_pipeline(self):

        original_ticket = Ticket(
            ticket_id="T101",
            customer_id="C201",
            message="  <p>MY PAYMENT failed &amp; Please Help</p>  ",
            category="Payment",
        )

        cleaned_ticket = clean_ticket(original_ticket)

        # Verify cleaned message.
        self.assertEqual(
            cleaned_ticket.message,
            "my payment failed & please help",
        )

        # Verify a new object was created.
        self.assertIsNot(
            original_ticket,
            cleaned_ticket,
        )

        # Verify original object was not modified.
        self.assertEqual(
            original_ticket.message,
            "  <p>MY PAYMENT failed &amp; Please Help</p>  ",
        )

        # Verify other fields were preserved.
        self.assertEqual(cleaned_ticket.ticket_id, "T101")
        self.assertEqual(cleaned_ticket.customer_id, "C201")
        self.assertEqual(cleaned_ticket.category, "Payment")
                
        
if __name__ == "__main__":
    unittest.main()