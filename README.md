# SauceDemo Automation Testing

This is my QA automation task submission. I built an automated test suite for the SauceDemo demo website (https://www.saucedemo.com/) using Python and Selenium with PyTest.

## Framework/Tools Used

- Python 3
- Selenium WebDriver (for browser automation)
- PyTest (for running and organizing the tests)

## Why I chose SauceDemo

SauceDemo is a demo site made specifically for practicing automation, it has stable elements and test accounts (like locked out user, standard user etc.) so it's a good site to write test cases around.

## Possible Test Cases (Scenarios I thought of)

Before automating, I listed out different scenarios that could be tested for this site:

**Login:**

- Login with valid username and password
- Login with wrong username
- Login with wrong password
- Login with both fields empty

**Add to Cart:**

- Add one product to cart, cart count should update
- Add multiple products, cart count should match
- Remove product from cart, count should go down

**Checkout:**

- Fill all checkout fields correctly, order should complete
- Leave first name empty, should show error
- Leave last name empty, should show error
- Leave zip code empty, should show error

I didn't automate all of these since the task asked for at least 3-4 main ones, but I wanted to note down the other scenarios I considered too.

## Test Cases I Automated

### TC01 - Login Test

**What I'm testing:** User should be able to login successfully using valid credentials.

Steps:

1. Open https://www.saucedemo.com/
2. Enter username: `standard_user`
3. Enter password: `secret_sauce`
4. Click the Login button

Expected Result: User gets redirected to the products/inventory page after clicking login.

Actual Result: User was redirected to the products page successfully.

Status: Pass

---

### TC02 - Failed Login Test

**What I'm testing:** Login should fail and show an error message when credentials are wrong.

Steps:

1. Open https://www.saucedemo.com/
2. Enter username: `wrong_user`
3. Enter password: `wrong_password`
4. Click the Login button

Expected Result: An error message appears saying the username and password don't match, and the user stays on the login page.

Actual Result: Error message was displayed correctly and login was blocked.

Status: Pass

---

### TC03 - Add to Cart Test

**What I'm testing:** A product can be added to the cart after logging in.

Steps:

1. Login using valid credentials
2. Click "Add to cart" button on a product (Sauce Labs Backpack)
3. Check the cart icon at top right

Expected Result: Cart icon badge shows "1", meaning the product got added successfully.

Actual Result: Cart badge updated to "1" as expected.

Status: Pass

---

### TC04 - Checkout Test

**What I'm testing:** Full checkout flow should work from adding a product to getting order confirmation.

Steps:

1. Login using valid credentials
2. Add a product to the cart
3. Click the cart icon, then click Checkout
4. Fill in First Name, Last Name, Zip Code
5. Click Continue
6. Click Finish

Expected Result: Order completes and "Thank you for your order!" message is shown.

Actual Result: Confirmation message was displayed and order completed successfully.

Status: Pass

Expected Result: Order completes and "Thank you for your order!" message is shown.

## Project Structure

sauce-demo-automation/
├── pages/
│ ├── login_page.py
│ ├── inventory_page.py
│ └── checkout_page.py
├── tests/
│ ├── test_login.py
│ ├── test_add_to_cart.py
│ └── test_checkout.py
├── conftest.py
├── requirements.txt
└── README.md

I split the code into pages and tests instead of putting everything in one file. Pages folder has the locators and actions for each page, tests folder has the actual test functions.

## Setup Instructions

1. Clone this repo

```bash
git clone <repo-url>
cd sauce-demo-automation
```

2. Create a virtual environment and activate it

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install the required packages

```bash
pip install -r requirements.txt
```

Chrome needs to be installed on your machine, Selenium handles the driver on its own.

## How to Run the Tests

To run all tests:

```bash
pytest -v
```

To run one specific test file:

```bash
pytest tests/test_login.py -v
```

## Notes

- I used WebDriverWait instead of time.sleep() so the tests wait for elements properly instead of just pausing for a fixed time.
- conftest.py opens and closes the browser for every test automatically.
- Test data used - username: standard_user, password: secret_sauce (these are demo credentials given by SauceDemo itself).
