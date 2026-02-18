# Selenium-Pytest-Automation-Project
Automation Testing Project using Python, Selenium, Pytest, Page Object Model (POM), HTML Reports, and Failure Screenshots for the SauceDemo E-commerce Web Application.  
This project demonstrates an end-to-end Automation Testing framework for an E-Commerce website.

## Project Deliverables

- Automated Test Scripts (Pytest)
- Page Object Model Framework
- HTML Test Execution Report
- Failure Screenshots
- Test Cases for Login, Cart, and Checkout
- GitHub Repository

## Tools Used
| Category | Tool |
|----------|------|
Programming Language | Python  
Automation Tool | Selenium WebDriver  
Testing Framework | Pytest  
Design Pattern | Page Object Model (POM)  
Reporting | Pytest HTML Report  
IDE | VS Code / PyCharm  
Browser | Chrome  

## Concepts Covered
- Selenium Web Automation
- Pytest Framework
- Page Object Model (POM)
- Explicit Waits (WebDriverWait)
- Assertions & Validations
- Test Reporting (HTML)
- Screenshot on Test Failure
- End-to-End Test Automation

## Test Modules Covered

### Login Tests
- Valid Login
- Invalid Login
- Empty Login
- Username Only Login
- Password Only Login

### Cart Tests
- Add Item to Cart
- Remove Item from Cart
- Add Multiple Items to Cart

### Checkout Tests
- Complete Checkout Flow
- Checkout Without First Name
- Checkout Without Last Name
- Cancel Checkout Flow

## Project Structure
| Folder/File | Description |
|-------------|-------------|
pages/ | Page Object Model classes  
tests/ | All test cases  
conftest.py | Test setup & WebDriver fixture  
screenshots/ | Failure screenshots  
reports/ | HTML test reports  
pytest.ini | Pytest configuration  

## How to Run the Project

1. Install dependencies  
pip install -r requirements.txt


2. Run all test cases  
pytest -v


3. Generate HTML Report  
pytest --html=reports/report.html


## Application Under Test
- SauceDemo (E-commerce Demo Website)

## Author
**Aakashi Deshwal**  
QA Automation Beginner | Selenium | Pytest | Python
