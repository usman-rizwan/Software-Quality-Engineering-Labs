from selenium import webdriver

with webdriver.Chrome() as driver:
    for url in ("https://www.google.com/", "https://www.w3schools.com", "https://www.tpointtech.com"):
        driver.get(url)
        print("Title:", driver.title)

    for _ in range(2):
        driver.back()
        print("After Back Title:", driver.title)

    driver.forward()
    print("After Forward Title:", driver.title)
