import time
from selenium import webdriver
from urban_routes_main_page import UrbanRoutesPage


def test_duration_custom_scooter_option():
    driver = webdriver.Chrome()
    driver.get('https://cnt-40f1fd73-8341-459a-8091-2b64d29eea26.containerhub.tripleten-services.com')

    urban_routes_page = UrbanRoutesPage(driver)

    # Use the "enter_locations" step to enter both locations
    urban_routes_page.enter_locations('East 2nd Street, 601', '1300 1st St')

    urban_routes_page.click_custom_option()
    time.sleep(2)
    urban_routes_page.click_scooter_icon()
    time.sleep(2)

    actual_value = urban_routes_page.get_duration_text()
    expected_value = "Duration"
    assert expected_value in actual_value, f"Expected '{expected_value}', but got '{actual_value}'"

    driver.quit()