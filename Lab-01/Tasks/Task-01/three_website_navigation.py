from selenium import webdriver

with webdriver.Chrome() as driver:
    for url in ("https://smiu.edu.pk", "https://www.saylanimit.com", "https://www.python.org/"):
        driver.get(url)
        print("Title:", driver.title)
        print("Current URL:", driver.current_url)

    for _ in range(2):
        driver.back()
        print("After Back Title:", driver.title)

    driver.forward()
    print("After Forward Title:", driver.title)
