from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
# This line helps hide the "automation" flag to reduce CAPTCHAs
options.add_argument("--disable-blink-features=AutomationControlled")

driver = webdriver.Chrome(options=options)

try:
    driver.get("https://www.google.com")
    driver.maximize_window()

    # --- STEP 1: YOUR VERIFICATION ---
    print("Action Required: Please complete the 'Not a Robot' verification.")
    wait = WebDriverWait(driver, 300)
    # The machine waits until the search bar is ready to type
    search_box = wait.until(EC.element_to_be_clickable((By.NAME, "q")))

    # --- STEP 2: AUTOMATIC SEARCH ---
    query = "Python automation tutorials"
    for char in query:
        search_box.send_keys(char)
        time.sleep(0.05)
    search_box.send_keys(Keys.RETURN)

    # --- STEP 3: NAVIGATE RESULTS ---
    wait.until(EC.presence_of_element_located((By.ID, "search")))
    
    # Get the list of result titles/links
    # Google result headers are usually <h3> tags
    results = driver.find_elements(By.CSS_SELECTOR, "h3")

    for i in range(len(results[:3])):  # Let's do the first 3 results
        # Refresh the list because going 'Back' can make elements "stale"
        fresh_results = driver.find_elements(By.CSS_SELECTOR, "h3")
        current_result = fresh_results[i]
        
        print(f"\nVisiting Result #{i+1}: {current_result.text}")
        
        # Scroll to the element so it's visible before clicking
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", current_result)
        time.sleep(1) 
        
        # Click the link
        current_result.click()
        time.sleep(3) # Let the page load

        # Show a snippet of what is in it (The Page Title)
        print(f"Content Title: {driver.title}")
        
        # Move to next search result link by going BACK
        print("Moving back to search results...")
        driver.back()
        
        # Wait for search page to reload
        wait.until(EC.presence_of_element_located((By.ID, "search")))
        time.sleep(2)

    print("\nMachine task complete.")

except Exception as e:
    print(f"An error occurred: {e}")