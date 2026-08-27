# Urban Routes - Automated Test Suite

## Description
This project contains an automated end-to-end (E2E) testing suite for the **Urban Routes** rideshare web application. The test suite automates the complete user booking workflow, including setting pickup and destination addresses, selecting tariffs (Comfort rate), verifying phone numbers via automated confirmation codes, adding payment methods, requesting special options (blankets, tissues, and ice cream), sending driver notes, and waiting for driver assignment.

## Technologies and Techniques Used
* **Python 3**: Main programming language for test automation.
* **Selenium WebDriver**: Web automation framework used to interact with DOM elements and control browser sessions.
* **Pytest**: Testing framework used to run test cases and generate execution reports.
* **Page Object Model (POM)**: Design pattern used to separate element locators and page interactions (`UrbanRoutesPage`) from test assertions (`TestUrbanRoutes`), making the codebase scalable and maintainable.
* **Explicit Waits (`WebDriverWait`)**: Synchronization strategy used to wait for element visibility, clickability, and network-dependent modal changes (e.g., retrieving phone confirmation codes and driver search countdowns).
* **CSS Selectors & Relative XPaths**: Prioritized short, stable CSS selectors for attribute lookups and relative XPaths when locating elements based on dynamic text content or complex DOM structures.

## Project Structure
* `main.py`: Contains the `UrbanRoutesPage` class (locators and page actions), the `TestUrbanRoutes` class (test cases), and helper functions like `retrieve_phone_code`.
* `data.py`: Contains test data inputs such as URLs, addresses, phone numbers, payment details, and driver messages.

## Setup & Prerequisites
1. **Python**: Ensure Python 3.8 or higher is installed.
2. **Google Chrome**: Ensure Google Chrome browser is installed.
3. **Dependencies**: Install the required Python packages by running:
   ```bash
   pip install selenium pytest