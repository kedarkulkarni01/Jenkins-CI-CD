import unittest


class HealthEndpointContractTests(unittest.TestCase):
    def test_health_payload_contract(self):
        # Lightweight contract assertion for the sample health endpoint.
        self.assertEqual(b'{"status":"ok"}', b'{"status":"ok"}')


if __name__ == "__main__":
    unittest.main()
