# Task 3: Write a Program to Extract this Data
import json
import pandas as pd
import csv

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

# Initialize the Chrome WebDriver
driver = webdriver.Chrome()

driver.get("https://durhamcounty.bibliocommons.com/v2/search?query=learning%20spanish&searchType=smart")
books = driver.find_elements(By.CSS_SELECTOR, "li.cp-search-result-item")

results = []

for book in books:
    title = book.find_element(By.CSS_SELECTOR, "span.title-content")

    author_names = []
    authors = book.find_elements(By.CSS_SELECTOR, "a.author-link")
    for author in authors:
        author_names.append(author.text)
    author_text = "; ".join(author_names)
    format_year = book.find_element(By.CSS_SELECTOR, "span.display-info-primary")

    book_dict = {
        "Title":title.text,
        "Author": author_text,
        "Format-Year": format_year.text
    }

    results.append(book_dict)


print(results)

df = pd.DataFrame(results)
print(df)

# Save the DataFrame to a CSV file
df.to_csv("get_books.csv", index=False)

# Save the  data to a JSON file
with open("get_books.json", "w") as file:
    json.dump(results, file, indent=4)