# Task 3: Write a Program to Extract this Data
import json
import pandas as pd

from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

# Initialize the Chrome WebDriver using Selenium Manager.
# ChromeDriverManager was initially used but caused a
# ChromeDriver error. Switching to webdriver.Chrome()
# resolved the issue.
driver = webdriver.Chrome()

# Website to scrape
driver.get("https://books.toscrape.com/")

# Find all the books listed
books = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")

# Create an empty list for the scraped data
results = []

# Loop through each book listing
for book in books:
    # Extract the full book title from the title attribute
    title = book.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("title")

    # Extract the book price
    price = book.find_element(By.CSS_SELECTOR, "p.price_color").text

    # Extract the star rating from the class attribute
    rating = book.find_element(By.CSS_SELECTOR, "p.star-rating").get_attribute("class")

    # Split the class attribute into a list
    rating = rating.split()

    # Store the extracted book data in a dictionary
    book_dict = {
        "Title":title,
        "Price": price,
        "Rating": rating[1]
    }

    # Append the dictionary to the results list
    results.append(book_dict)

print(results)

df = pd.DataFrame(results)
print(df)
# Verify the number of books and data fields
print("Total books found:", len(results))
print("Dataset Shape:", df.shape)

# Save the DataFrame to a CSV file
df.to_csv("get_books.csv", index=False)

# Save the  data to a JSON file
with open("get_books.json", "w") as file:
    json.dump(results, file, indent=4)

# Close the web browser and terminate the WebDriver session
driver.quit()