# LifeLink – Blood Donation Management System

## About the Project

LifeLink is a web-based application developed using Python and Django. It is designed to support blood donation management by organizing donor information, blood requests, and blood inventory.

The project aims to make blood donation-related information easier to manage through a web-based platform.

## Technologies Used

- Python
- Django
- HTML
- CSS
- JavaScript
- SQLite / [Your database]

## Main Modules

- **Accounts:** User account management.
- **Donors:** Donor information management.
- **Blood Requests:** Blood request management.
- **Inventory:** Blood inventory management.
- **Dashboard:** Application dashboard.
  
## Project Structure

```text
LifeLink/
│
├── accounts/
├── blood_requests/
├── dashboard/
├── donors/
├── inventory/
├── lifelink/
├── static/
├── templates/
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/Bokkareshma/LifeLink.git
```

2. Open the project folder:

```bash
cd LifeLink
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the environment (Windows):

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Apply database migrations:

```bash
python manage.py migrate
```

7. Run the application:

```bash
python manage.py runserver
```

8. Open your browser:

```text
http://127.0.0.1:8000/
```

## Screenshots

### Home Page
![Home Page](screenshots/home.png/homes.png/homee.png/homme.png)

### Login Page
![Login Page](screenshots/login.png)

### Registration Page
![Registration Page](screenshots/register.png (2)/register.png (3))

### Dashboard
![Dashboard](screenshots/dashboard.png/dashboard.png (2)/dashboard.png (3))

### Donor Management
![Donor Management](screenshots/donors.png/donor.png (2)/donor-dashboard.png/donor-dashboard.png (2))



## Future Enhancements

- Improve donor search and management.
- Enhance blood inventory tracking.
- Improve the user interface.
- Add additional features for blood request management.

## Author

**Reshma**

GitHub: https://github.com/Bokkareshma
