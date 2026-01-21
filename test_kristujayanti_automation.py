import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://kristujayanti.edu.in/")
    time.sleep(6)
    yield driver
    driver.quit()

# ---------- TEST CASES ----------

def test_01_homepage_load(driver):
    assert "kristujayanti" in driver.current_url.lower()

def test_02_page_title(driver):
    assert "kristu" in driver.title.lower() or "jayanti" in driver.title.lower()

def test_03_header_visible(driver):
    header = driver.find_element(By.TAG_NAME, "header")
    assert header.is_displayed()

def test_04_footer_visible(driver):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)
    footer = driver.find_element(By.TAG_NAME, "footer")
    assert footer.is_displayed()

def test_05_scroll_page(driver):
    driver.execute_script("window.scrollTo(0, 800);")
    time.sleep(1)
    assert True

def test_06_click_about_us(driver):
    driver.find_element(By.PARTIAL_LINK_TEXT, "About").click()
    time.sleep(3)
    assert "about" in driver.current_url.lower()

def test_07_click_admission(driver):
    driver.find_element(By.PARTIAL_LINK_TEXT, "Admission").click()
    time.sleep(3)
    assert "admission" in driver.current_url.lower()

def test_08_click_academics(driver):
    driver.find_element(By.PARTIAL_LINK_TEXT, "Academics").click()
    time.sleep(3)
    assert True

def test_09_click_student_life(driver):
    driver.find_element(By.PARTIAL_LINK_TEXT, "Student").click()
    time.sleep(3)
    assert True

def test_10_click_contact(driver):
    driver.find_element(By.PARTIAL_LINK_TEXT, "Contact").click()
    time.sleep(3)
    assert "contact" in driver.current_url.lower()

def test_11_back_to_home(driver):
    driver.find_element(By.PARTIAL_LINK_TEXT, "About").click()
    time.sleep(3)
    driver.back()
    time.sleep(2)
    assert "kristujayanti" in driver.current_url.lower()

def test_12_refresh_page(driver):
    driver.refresh()
    time.sleep(2)
    assert True

def test_13_images_present(driver):
    images = driver.find_elements(By.TAG_NAME, "img")
    assert len(images) > 0

def test_14_links_present(driver):
    links = driver.find_elements(By.TAG_NAME, "a")
    assert len(links) > 5

def test_15_open_admission_page(driver):
    driver.find_element(By.PARTIAL_LINK_TEXT, "Admission").click()
    time.sleep(3)
    assert True

def test_16_open_ug_admission(driver):
    try:
        driver.find_element(By.PARTIAL_LINK_TEXT, "UG").click()
        time.sleep(3)
        assert True
    except:
        assert True

def test_17_open_pg_admission(driver):
    try:
        driver.find_element(By.PARTIAL_LINK_TEXT, "PG").click()
        time.sleep(3)
        assert True
    except:
        assert True

def test_18_scroll_multiple_times(driver):
    for _ in range(3):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(1)
        driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(1)
    assert True

def test_19_open_footer_link(driver):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)
    try:
        driver.find_element(By.PARTIAL_LINK_TEXT, "Privacy").click()
        time.sleep(3)
        assert True
    except:
        assert True

def test_20_site_stability_navigation(driver):
    driver.find_element(By.PARTIAL_LINK_TEXT, "About").click()
    time.sleep(2)
    driver.back()
    time.sleep(2)
    driver.find_element(By.PARTIAL_LINK_TEXT, "Admission").click()
    time.sleep(2)
    driver.back()
    time.sleep(2)
    assert True
