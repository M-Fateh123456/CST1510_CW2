# COVID-19 Data Dashboard

A Streamlit application for viewing COVID-19 data, statistics and records.

---

## About

The project is a web application built with python and streamlit. It requires users to register or login to view and explore COVID-19 data and manage records. It allows them to add, update or delete information as well. The data has been obtained using the disease.sh API(https://disease.sh/v3/covid-19/countries) and stored in an SQLite database.

## Features

- **Secure login** – registration and sign-in with bcrypt-hashed passwords
- **SQLite database** – sotres user accounts and COVID-19 records
- **Data page** – allows the user to filter, search and view data records
- **Dashboard** - displays the statistics, tables and data to help explore the data
- **Record Management** - allows the user to add, update or delete any records they want
- **External data** – COVID-19 country data fetched and loaded automatically from the  *(https://disease.sh/v3/covid-19/countries)*

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt |
| Data | pandas, requests |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/M-Fateh123456/CST1510_CW2
cd CST1510_CW2
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python fetch_data.py               # download the data
python load_data.py                # load it into the database
streamlit run main.py
```

### Configuration

API keys are stored in `.streamlit/secrets.toml`. **Never commit this file.**

```toml
API_KEY = "your-key-here"
```

## Usage

1. **Register** - enter a new username and password to create a new user account
2. **log in** - using an existing username and password
3. **Data page** - page to search, explore, filter and view the COVID-19 records
4. **Manage data** - Add, update or delete records


## Project Structure

```text
CST1510_CW2/
├── main.py              # Streamlit entry point (login / home)
├── fetch_data.py        # Retrieves the actual COVID-19 data from the API
├── load_data.py         # Loads the data into the Database
│
│
├── pages/
│   ├── 1_Data.py        # Data dashboard and CRUD
│   ├── 2_Dashboard.py   # Displays statistics and tables
│   ├── 3_Manage.py      # Allows the user to manage the records like adding, updating or deleting
│
│
├── app_model/
│   ├── __init__.py      # Makes app_model a python package
│   ├── db.py            # Connects to the SQLite database
│   ├── schema.py        # Database table definitions
│   ├── users.py         # User registration and login
│   ├── records.py       # CRUD functions for records
│   └── session.py       # Handles user login sessions
│
│
│
├── DATA/                # Stores the raw COIVD-19 data and SQLite file
│   ├── raw.csv          # Raw COVID-19 dataset
│   └── app.db           # SQLite database
│
├── requirements.txt
├── .gitignore           # Files git should ignore
└── README.md            # Project documentation
```

## Security

- **Passwords** - are hashed and salted with **bcrypt**; plain-text passwords are never stored. They are then stored in the database. 
- **Login verification** - bcrypt checks the password entered by the user against the stored hash. 
- **Parameterised SQL queries** are used to prevent SQL injection.
- **Git security** - the .gitignore file excludes sensitive files such as database files or user files from being added to git. 

## Deployment (optional)

To deploy on **Streamlit Community Cloud**:

1. Push the repository to GitHub.
2. Create a new app at [share.streamlit.io](https://share.streamlit.io) and select `main.py`.
3. Paste the contents of `secrets.toml` under *Settings → Secrets*.

*If you do not deploy, delete this section and the Live App link above.*

## Author

**Name:** - Muhammad Fateh Laghari · Student ID - M01107913 · [GitHub](https://github.com/M-Fateh123456)
Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Data:** *https://disease.sh/v3/covid-19/countries*
- **Libraries:** [requests](https://docs.python-requests.org/en/latest/index.html),  [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/)
- **Generative AI:*Used ChatGPT for help in understanding, fixing errors and actually trying to understand why the error even occured.* 
