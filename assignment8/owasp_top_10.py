import pandas as pd

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

# Initialize the Chrome WebDriver
driver = webdriver.Chrome()

# Get the OWASP Top 10:2025 website
driver.get("https://top10.owasp.org/2025/")

# Create empty lists to store the extracted data
links = []
ordered_list_elements = []

try:
    # Locate the OWASP Top 10 heading using XPath
    heading = driver.find_element(
        By.XPATH, '//h3[@id="top-102025-list"]')
    
    # Use XPath sibling navigation to locate the ordered list
    # Select the first following ordered list and retrieve all anchor tags within its list items.
    ordered_list_elements = heading.find_elements(
        By.XPATH, 'following-sibling::ol[1]/li/a')

    # Loop through each anchor element
    for link in ordered_list_elements:
        # Display the risk title and corresponding URL
        print(f"{link.text}: {link.get_attribute('href')}")

        # Remove unnecessary whitespace
        title = link.text.strip()

        # Get the URL from the attribute
        url = link.get_attribute("href")

        # Append record as a dictionary
        if title and url:
            links.append({"name": title, "url": url})

# Handle missing HTML elements
except NoSuchElementException: # find_element() raises this exception if nothing matches
    print("The OWASP Top 10 section was not found.")

# Verify extracted data
print("Total links found:", len(links))
print(links)
print("Total elements found:", len(ordered_list_elements))

# Convert the extracted OWASP security risks into a DataFrame
df = pd.DataFrame(links)

# Export the results to a CSV file
df.to_csv("owasp_top_10.csv", index=False)

# Verify the exported data
print(df)
print("Dataset Shape:", df.shape)

# Close the web browser and terminate the WebDriver session
driver.quit()

