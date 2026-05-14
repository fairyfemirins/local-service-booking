# Local Service Booking App: Reproducible Tutorial

## 1. Prerequisites
- Python 3.8+
- Git

---

## 2. Setup
```bash
# Clone the repository
git clone https://github.com/fairyfemirins/local-service-booking.git
cd local-service-booking

# Set up a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

## 3. Run the Application
```bash
# Start the Flask development server
python3 app.py
```

Open your browser and navigate to:
```
http://127.0.0.1:5000
```

---

## 4. Test the Features

### 4.1 Register and Log In
1. Click "Register" on the homepage.
2. Fill in your username, password, and role (customer or provider).
3. Click "Register".
4. Log in with your credentials.

Expected output:
- A success message: "Registration successful! Please log in."
- After login: "Logged in successfully!"

### 4.2 Browse Services
1. Click "Services" in the navigation bar.
2. View available services and providers.

Expected output:
- A list of mock services (e.g., Plumbing, Electrical).

### 4.3 Book a Service
1. Click "Book Now" on a service.
2. Select a date and time for the appointment.
3. Click "Confirm Booking".

Expected output:
- A success message: "Booking confirmed!"

---

## 5. Extend the Application
- **Add Payments:** Integrate Stripe or PayPal for secure payments.
- **Add Chat:** Implement real-time chat between customers and providers.
- **Deploy:** Host on Render, Vercel, or AWS.

---

## 6. License
MIT