OTP Verification System with Countdown Timer
Project Overview

This project is a web-based OTP (One-Time Password) verification system built using Python and Flask. It includes a countdown timer that prevents users from requesting OTP multiple times within a short period, improving security and system efficiency.

Features
Countdown timer for OTP resend restriction
Prevents repeated OTP requests
Web-based interface using Flask
Real-time frontend-backend communication
Lightweight and easy to run
Technologies Used
Python
Flask
HTML
JavaScript (Fetch API)
Project Structure

project/
│── app.py
│── templates/
│ └── index.html

How It Works
User opens the website
Clicks on the Send OTP button
Frontend sends request to backend (/request_otp)
Backend checks cooldown time
If allowed, OTP is sent (simulated)
Timer starts and disables button
After countdown, button is enabled again
Installation and Setup
Clone the repository
git clone https://github.com/your-username/otp-timer-project.git
cd otp-timer-project
Install dependencies
pip install flask
Run the application
python app.py
Open in browser
http://127.0.0.1:5000
Limitations
Supports only single user (no database)
OTP sending is simulated only
Uses global variables (not production-ready)
Future Enhancements
Email or SMS OTP integration
Database support (MySQL or SQLite)
Multi-user authentication system
Improved UI using CSS frameworks
Full login and verification system
Author

Name-Yogesh
RTU No: 23EJCCS852

Institution

JECRC Foundation
Session: 2025–26

License

This project is for academic purposes.
