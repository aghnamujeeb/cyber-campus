incidents = [
    {
        "type": "phishing",
        "department": "Admin Office",
        "story": "An email says: 'Your account will be locked. Send your password now.'",
        "options": [
            ("best", "Train staff and turn on the email filter (150 coins)", "This stops the attack at its source."),
            ("average", "Send a warning email to staff (free)", "A warning helps, but the email still arrives."),
            ("poor", "Ignore the email (free)", "Someone may share their password."),
        ],
    },
    {
        "type": "weak password",
        "department": "Student Portal",
        "story": "Many students are using '123456' as their password.",
        "options": [
            ("best", "Require strong passwords and two-step login (150 coins)", "A guessed password alone is no longer enough."),
            ("average", "Ask students to change their passwords (free)", "Some will, but many will not."),
            ("poor", "Do nothing (free)", "Attackers try common passwords first."),
        ],
    },
    {
        "type": "data leak",
        "department": "Library",
        "story": "A file with member phone numbers is open to anyone with the link.",
        "options": [
            ("best", "Close the link, limit access and inform members (150 coins)", "You stopped the leak and warned those affected."),
            ("average", "Close the link only (free)", "The leak stops, but members do not know the risk."),
            ("poor", "Leave it, nobody will find it (free)", "Hidden links are often found and shared."),
        ],
    },
    {
        "type": "malware",
        "department": "Computer Lab",
        "story": "A lab PC shows strange pop-ups after someone used a USB drive.",
        "options": [
            ("best", "Disconnect the PC and run a full scan (150 coins)", "Isolating it stops the malware from spreading."),
            ("average", "Run a quick scan later (free)", "It may spread before you scan."),
            ("poor", "Close the pop-ups and continue (free)", "The malware is still running."),
        ],
    },
    {
        "type": "suspicious login",
        "department": "Admin Office",
        "story": "An admin account logged in from another country at 3 AM.",
        "options": [
            ("best", "Lock the account, reset the password and check the logs (150 coins)", "You blocked access and checked the damage."),
            ("average", "Send the admin a message (free)", "The intruder stays inside while you wait."),
            ("poor", "Assume it is a mistake (free)", "Unusual logins should always be checked."),
        ],
    },
]