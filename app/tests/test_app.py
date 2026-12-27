import unittest

from app import response_for_path


class ResponseContractTests(unittest.TestCase):
    def test_health_endpoint_contract(self):
        status, content_type, body = response_for_path("/health")
        self.assertEqual(status, 200)
        self.assertEqual(content_type, "application/json")
        self.assertEqual(body, b'{"status":"ok"}')

    def test_root_endpoint_contract(self):
        status, content_type, body = response_for_path("/")
        self.assertEqual(status, 200)
        self.assertTrue(content_type.startswith("text/plain"))
        self.assertIn(b"Jenkins CI/CD", body)


if __name__ == "__main__":
    unittest.main()
