from selenium import webdriver

with webdriver.Chrome() as driver:
    driver.get("https://www.python.org/")
    before_refresh = driver.title
    driver.refresh()
    after_refresh = driver.title

    print("Title before refresh:", before_refresh)
    print("Title after refresh:", after_refresh)
    if before_refresh == after_refresh:
        print("The title remained the same before and after refresh.")
    else:
        print("The title changed after refresh.")
