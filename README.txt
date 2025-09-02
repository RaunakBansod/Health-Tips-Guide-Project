Health Solutions Website

A modern, user-friendly health solutions web application built with Python (Flask).
The platform provides multiple sections including Home, Chatbot, Blog, FAQs, Sign In/Up, and more with a clean, professional UI.

Features

Home Page – Overview of services with attractive design

AI Chatbot – Health-related chatbot (Gemini API or free fallback) for live query handling

Blog Section – Share health-related articles & updates

FAQs Section – Commonly asked health queries with answers

Authentication – User Sign In / Sign Up pages with form handling

Dark/Light Mode – Toggle theme button in navbar

Attractive UI – Modern layouts, responsive design, and free backgrounds

Responsive – Works smoothly on desktop, tablet, and mobile

🛠️ Tech Stack

Backend: Python, Flask

Frontend: HTML5, CSS3, Bootstrap/Tailwind (for styling)

Templates: Jinja2

Database: SQLite (default) or extendable to MySQL/PostgreSQL

APIs: Gemini AI API (for chatbot functionality, optional)

Project Structure
health-solutions/
│
├── app.py                  # Main Flask app  
├── templates/              # HTML templates (home, signin, signup, blog, chatbot, etc.)  
│   ├── base.html  
│   ├── home.html  
│   ├── signin.html  
│   ├── signup.html  
│   ├── chatbot.html  
│   └── blog.html  
│
├── static/                 # Static files (CSS, JS, Images)  
│   ├── css/  
│   │   └── styles.css  
│   └── images/  
│
├── .env                    # Store API keys (e.g., Gemini API key)  
├── requirements.txt        # Dependencies  
└── README.md               # Project documentation  

Installation

Clone the repository:

git clone https://github.com/your-username/health-solutions.git
cd health-solutions


Create and activate virtual environment:

python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows


Install dependencies:

pip install -r requirements.txt


Add environment variables in .env:

GEMINI_API_KEY=your_api_key_here


Run the app:

flask run


Open in browser:

http://127.0.0.1:5000

Usage

Visit the Home page for an overview.

Use the Chatbot to ask health-related questions.

Explore the Blog for articles.

Check FAQs for quick answers.

Sign In / Sign Up to create an account.
