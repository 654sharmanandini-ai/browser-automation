from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


def main():
    # Setup Chrome driver
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install())
    )
    driver.maximize_window()

    try:
        # Open website
        driver.get("https://jqueryui.com/droppable/")

        wait = WebDriverWait(driver, 10)

        # Switch to iframe
        wait.until(
            EC.frame_to_be_available_and_switch_to_it(
                (By.CLASS_NAME, "demo-frame")
            )
        )

        # Locate elements
        source = wait.until(
            EC.visibility_of_element_located((By.ID, "draggable"))
        )
        target = wait.until(
            EC.visibility_of_element_located((By.ID, "droppable"))
        )

        # Perform drag and drop
        actions = ActionChains(driver)
        actions.click_and_hold(source)
        actions.pause(1)
        actions.move_to_element(target)
        actions.pause(1)
        actions.release()
        actions.perform()

        # Take screenshot (optional but good for GitHub)
        driver.save_screenshot("drag_and_drop_result.png")

        # Keep browser open until user decides
        input("Automation complete. Press ENTER to close browser...")

    finally:
        driver.quit()


if __name__ == "__main__":
    main()
