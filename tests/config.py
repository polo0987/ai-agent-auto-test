"""Parameterized configuration for test environment."""


class Config:
    BASE_URL = "http://localhost:8000"
    API_BASE_URL = "http://localhost:8000/api"

    # Test user credentials
    ADMIN_USERNAME = "admin"
    ADMIN_PASSWORD = "admin123"
    TESTER_USERNAME = "tester"
    TESTER_PASSWORD = "test123"

    # Browser settings
    HEADLESS = True
    SLOW_MO = 0  # milliseconds
    VIEWPORT_WIDTH = 1280
    VIEWPORT_HEIGHT = 720

    # Timeouts
    DEFAULT_TIMEOUT = 10000  # 10 seconds
    NAVIGATION_TIMEOUT = 15000  # 15 seconds
