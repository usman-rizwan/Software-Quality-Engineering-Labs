from selenium import webdriver

with webdriver.Chrome() as driver:
    driver.maximize_window()
    driver.get("https://smiu.edu.pk")
    print("First Site Title:", driver.title)
    print("First Site URL:", driver.current_url)

    driver.get("https://www.python.org/")
    print("Second Site Title:", driver.title)
    print("Second Site URL:", driver.current_url)

    driver.back()
    print("After Back Current Title:", driver.title)
    driver.forward()
    print("After Forward Current Title:", driver.title)
    driver.refresh()
    print("After Refresh Current Title:", driver.title)
