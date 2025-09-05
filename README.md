# Password Strength Checker & Breach Detector
A Python tool that evaluates password strength, checks against a local common password blacklist, and detects whether a password has appeared in known data breaches using the HaveIBeenPwned API. Provides suggestions for stronger passwords if the input is weak.

- Local password blacklist check (catch common passwords like "123456", "password").
- Password strength scoring using entropy calculation.
- Integration with HaveIBeenPwned API for compromised password detection.
- Password suggestions for weak passwords.
- Clean CLI interface; optional GUI/web upgrade possible.

## **Usage**
```markdown
Run the script:
```bash
py main.py

# Future Improvements:

- GUI version with color-coded feedback.
- Bulk password checking from CSV files.
- Integration with password managers.
- Web interface with Flask or FastAPI.
