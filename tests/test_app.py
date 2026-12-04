import unittest
import app as website

class ElectricityAppTests(unittest.TestCase):
    def setUp(self):
        self.client = website.app.test_client()

    def test_home_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Let's do the numbers", response.data)

    def test_valid_prediction(self):
        response = self.client.post("/", data={
            "units": "250", "connection_type": "Domestic", "month": "November"
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"ESTIMATED BILL AMOUNT", response.data)

    def test_invalid_units(self):
        response = self.client.post("/", data={
            "units": "0", "connection_type": "Domestic", "month": "November"
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Units must be between 1 and 5,000.", response.data)

    def test_health(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["status"], "ok")

if __name__ == "__main__":
    unittest.main()
