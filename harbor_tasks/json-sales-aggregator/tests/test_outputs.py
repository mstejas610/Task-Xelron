import json
import sys
import unittest
from pathlib import Path

OUTPUT_PATH = Path("/app/output.json")


def load_output():
    return json.loads(OUTPUT_PATH.read_text())


class TestOutputFile(unittest.TestCase):
    def test_output_file_exists(self):
        self.assertTrue(OUTPUT_PATH.exists(), "File /app/output.json does not exist")

    def test_output_is_valid_json(self):
        data = load_output()
        self.assertIsInstance(data, dict, "Output should be a JSON object")

    def test_has_required_keys(self):
        data = load_output()
        self.assertIn("product_summaries", data, "Missing 'product_summaries' key")
        self.assertIn("grand_total_revenue", data, "Missing 'grand_total_revenue' key")
        self.assertIn(
            "grand_total_quantity", data, "Missing 'grand_total_quantity' key"
        )

    def test_product_summaries_is_list(self):
        data = load_output()
        self.assertIsInstance(
            data["product_summaries"], list, "'product_summaries' should be a list"
        )

    def test_product_summaries_count(self):
        data = load_output()
        summaries = data["product_summaries"]
        self.assertEqual(
            len(summaries), 3, f"Expected 3 product summaries, got {len(summaries)}"
        )

    def test_product_summaries_sorted(self):
        data = load_output()
        products = [s["product"] for s in data["product_summaries"]]
        self.assertEqual(
            products,
            sorted(products),
            f"Product summaries not sorted alphabetically: {products}",
        )

    def test_product_a_aggregation(self):
        data = load_output()
        summaries = {s["product"]: s for s in data["product_summaries"]}
        self.assertIn("Widget A", summaries, "Missing 'Widget A' in summaries")
        widget_a = summaries["Widget A"]
        self.assertEqual(
            widget_a["total_quantity"],
            8,
            f"Widget A total_quantity: expected 8, got {widget_a['total_quantity']}",
        )
        self.assertEqual(
            widget_a["total_revenue"],
            80.00,
            f"Widget A total_revenue: expected 80.00, got {widget_a['total_revenue']}",
        )

    def test_product_b_aggregation(self):
        data = load_output()
        summaries = {s["product"]: s for s in data["product_summaries"]}
        self.assertIn("Widget B", summaries, "Missing 'Widget B' in summaries")
        widget_b = summaries["Widget B"]
        self.assertEqual(
            widget_b["total_quantity"],
            7,
            f"Widget B total_quantity: expected 7, got {widget_b['total_quantity']}",
        )
        self.assertEqual(
            widget_b["total_revenue"],
            178.50,
            f"Widget B total_revenue: expected 178.50, got {widget_b['total_revenue']}",
        )

    def test_product_c_aggregation(self):
        data = load_output()
        summaries = {s["product"]: s for s in data["product_summaries"]}
        self.assertIn("Widget C", summaries, "Missing 'Widget C' in summaries")
        widget_c = summaries["Widget C"]
        self.assertEqual(
            widget_c["total_quantity"],
            1,
            f"Widget C total_quantity: expected 1, got {widget_c['total_quantity']}",
        )
        self.assertEqual(
            widget_c["total_revenue"],
            100.00,
            f"Widget C total_revenue: expected 100.00, got {widget_c['total_revenue']}",
        )

    def test_grand_total_revenue(self):
        data = load_output()
        self.assertEqual(
            data["grand_total_revenue"],
            358.50,
            f"Expected grand_total_revenue 358.50, got {data['grand_total_revenue']}",
        )

    def test_grand_total_quantity(self):
        data = load_output()
        self.assertEqual(
            data["grand_total_quantity"],
            16,
            f"Expected grand_total_quantity 16, got {data['grand_total_quantity']}",
        )


if __name__ == "__main__":
    result = unittest.main(exit=False, verbosity=2)
    sys.exit(0 if result.result.wasSuccessful() else 1)
