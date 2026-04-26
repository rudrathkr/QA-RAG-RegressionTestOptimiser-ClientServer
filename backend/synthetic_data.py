test_cases = [
    {
        "id": "TC_001",
        "title": "Verify reset password email is sent to registered user",
        "component": "Password Reset",
        "requirement": "User should receive reset password email for registered email address.",
        "past_runs": ["pass", "pass", "pass", "fail"],
        "defects": ["BUG_101"],
        "criticality": 4
    },
    {
        "id": "TC_002",
        "title": "Verify reset password link expires after configured time",
        "component": "Password Reset",
        "requirement": "Reset password link should expire after 15 minutes.",
        "past_runs": ["fail", "fail", "pass", "fail"],
        "defects": ["BUG_102", "BUG_118"],
        "criticality": 5
    },
    {
        "id": "TC_003",
        "title": "Verify used reset password link cannot be reused",
        "component": "Password Reset",
        "requirement": "Used reset password links must become invalid.",
        "past_runs": ["pass", "fail", "fail", "pass"],
        "defects": ["BUG_119"],
        "criticality": 5
    },
    {
        "id": "TC_004",
        "title": "Verify login with valid credentials",
        "component": "Login",
        "requirement": "User should be able to login with valid username and password.",
        "past_runs": ["pass", "pass", "pass", "pass"],
        "defects": [],
        "criticality": 3
    },
    {
        "id": "TC_005",
        "title": "Verify password complexity validation",
        "component": "Password Reset",
        "requirement": "Password must contain uppercase, lowercase, number, and special character.",
        "past_runs": ["pass", "fail", "pass", "pass"],
        "defects": ["BUG_120"],
        "criticality": 4
    },
    {
        "id": "TC_006",
        "title": "Verify edit profile saves updated phone number",
        "component": "Profile",
        "requirement": "User should be able to update profile phone number.",
        "past_runs": ["pass", "pass", "pass", "pass"],
        "defects": [],
        "criticality": 2
    }
]