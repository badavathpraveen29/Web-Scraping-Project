# Web Scraping

## What is Web Scraping?

Web scraping is the process of automatically extracting data from websites using programs or scripts instead of manually searching, copying, and collecting information.

It helps collect large amounts of data efficiently and saves time.

## Applications of Web Scraping

Web scraping is widely used in:

- **Python Development:** Automating data collection from websites.
- **Data Science:** Gathering datasets for analysis and visualization.
- **Artificial Intelligence & Machine Learning:** Collecting data for training and testing ML models.
- **Automation:** Automating repetitive tasks such as collecting prices, news, and other website information.

## Types of Web Scraping

### 1. Static Website Scraping

Static websites contain information directly in their HTML source code. The required content can generally be accessed without executing JavaScript.

**Tools Used:**

- `Requests` – Sends HTTP requests to retrieve webpage content.
- `BeautifulSoup` – Parses HTML and extracts the required information.

**Basic Workflow:**

1. Send an HTTP request using Requests.
2. Retrieve the webpage's HTML content.
3. Parse the HTML using BeautifulSoup.
4. Extract the required data.

### 2. Dynamic Website Scraping

Dynamic websites generate or update content using JavaScript. Frameworks such as React and Angular are commonly used to build these websites.

In some cases, the required information is loaded only after an event, such as scrolling, clicking a button, or waiting for an API response.

**Tools Used:**

- `Playwright` – Automates browser interactions and handles dynamic webpage content.
- `Selenium` – Automates web browsers to interact with dynamic websites.

**Basic Workflow:**

1. Launch a browser using Playwright or Selenium.
2. Navigate to the required webpage.
3. Wait for the necessary content to load.
4. Perform interactions if required (clicking, scrolling, etc.).
5. Extract the required information.

## Static vs Dynamic Website Scraping

| Feature            | Static Websites         | Dynamic Websites            |
| ------------------ | ----------------------- | --------------------------- |
| Content Loading    | Available in HTML       | May load through JavaScript |
| Tools              | Requests, BeautifulSoup | Playwright, Selenium        |
| Browser Automation | Usually not required    | Often required              |
| Complexity         | Relatively simple       | Relatively complex          |

## Key Takeaway

- Use **Requests + BeautifulSoup** when the required data is available in the HTML response.
- Use **Playwright or Selenium** when browser interaction or JavaScript execution is needed to access the required content.

**Note:** Not every React or Angular website requires browser automation. If the required data is available through an accessible API or directly in the HTML response, it may be possible to collect it without Selenium or Playwright.
