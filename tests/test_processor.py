import csv
import tempfile
import unittest

from pathlib import Path

from ticket_engine.processor import process_tickets


class TestTicketProcessor(unittest.TestCase):

    def test_complete_processing_pipeline(self):

        with tempfile.TemporaryDirectory() as temp_dir:

            base_dir = Path(temp_dir)

            input_file = base_dir / "input.csv"
            valid_file = base_dir / "valid.csv"
            rejected_file = base_dir / "rejected.csv"

            # Create test input data.
            with open(
                input_file,
                "w",
                newline="",
                encoding="utf-8",
            ) as file:

                writer = csv.writer(file)

                writer.writerow([
                    "ticket_id",
                    "customer_id",
                    "message",
                    "category",
                ])

                # Valid ticket containing HTML.
                writer.writerow([
                    "T301",
                    "C401",
                    "<p>MY PAYMENT failed &amp; Please Help</p>",
                    "Payment",
                ])

                # Business validation failure.
                writer.writerow([
                    "T302",
                    "C402",
                    "   ",
                    "Payment",
                ])

                # Structural validation failure: extra value.
                writer.writerow([
                    "T303",
                    "C403",
                    "Delivery delayed",
                    "Delivery",
                    "unexpected",
                ])

            # Execute the complete processor.
            results = process_tickets(
                input_path=input_file,
                valid_output_path=valid_file,
                rejected_output_path=rejected_file,
            )

            # Verify processing counts.
            self.assertEqual(results["valid_count"], 1)
            self.assertEqual(results["rejected_count"], 2)

            # Read valid output.
            with open(
                valid_file,
                "r",
                encoding="utf-8",
                newline="",
            ) as file:

                valid_records = list(csv.DictReader(file))

            # Verify cleaned message.
            self.assertEqual(len(valid_records), 1)

            self.assertEqual(
                valid_records[0]["message"],
                "my payment failed & please help",
            )

            # Read rejected output.
            with open(
                rejected_file,
                "r",
                encoding="utf-8",
                newline="",
            ) as file:

                rejected_records = list(csv.DictReader(file))

            self.assertEqual(len(rejected_records), 2)

            rejection_reasons = [
                record["rejection_reason"]
                for record in rejected_records
            ]

            self.assertIn(
                "Ticket message cannot be empty",
                rejection_reasons,
            )

            self.assertIn(
                "Row contains extra values",
                rejection_reasons,
            )


if __name__ == "__main__":
    unittest.main()