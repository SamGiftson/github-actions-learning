
import unittest

from app import app, add_numbers, greet


class TestApp(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        app.config["SECRET_KEY"] = "test-secret-key"
        self.client = app.test_client()

    def test_add_numbers(self):
        self.assertEqual(add_numbers(2, 3), 5)

    def test_greet(self):
        self.assertEqual(greet("Sam"), "Hello, Sam!")

    def test_login_page_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Welcome back", response.data)

    def test_valid_login(self):
        response = self.client.post(
            "/",
            data={"username": "admin", "password": "admin@123"},
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Login successful!", response.data)

    def test_invalid_login(self):
        response = self.client.post(
            "/",
            data={"username": "admin", "password": "wrong-password"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Invalid username or password.", response.data)

    def test_dashboard_requires_login(self):
        response = self.client.get("/dashboard")
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.headers["Location"].endswith("/"))

    def test_logout(self):
        self.client.post(
            "/",
            data={"username": "admin", "password": "admin@123"},
        )
        response = self.client.get("/logout", follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Welcome back", response.data)

    def test_health_endpoint(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"status": "healthy"})


if __name__ == "__main__":
    unittest.main()

