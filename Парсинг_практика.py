from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome(service = Service(ChromeDriverManager().install()))
driver.get("https://www.russiadiscovery.ru")
wait = WebDriverWait(driver, 10)



#ПРИ ЗАПУСКЕ БРАУЗЕРА ПОЖАЛУЙСТА РАЗВЕРНИТЕ ОКНО ДО ПОЛНОГО РАЗМЕРА



# Кнопка Журнал

journal_button = wait.until(
    EC.element_to_be_clickable((By.LINK_TEXT, "Журнал"))
)
journal_button.click()


# Открываем "Самое важное"

most_imp_button = wait.until(
    EC.element_to_be_clickable((By.LINK_TEXT, "Самое важное"))
)
driver.execute_script("arguments[0].scrollIntoView(true);", most_imp_button)
driver.execute_script("arguments[0].click();", most_imp_button)


# Получем информацию
body = wait.until(
    EC.presence_of_all_elements_located((By.CLASS_NAME, "d-post-item__body"))
)
print("=== Самое Важное ===")
if not body:
    print("Элементы не найдены")
    
for i in body:
    title = i.find_element(By.CLASS_NAME, "d-post-item__name").text
    intro = i.find_element(By.CLASS_NAME, "d-post-item__intro").text
    author = i.find_element(By.CLASS_NAME, "d-post-item__writers").text
    date = i.find_element(By.CLASS_NAME, "d-post-item__date-value").text

    print(f"{date}-'{title}' : {intro} - {author}")


# Возвращаемся на исходную страницу
driver.get("https://www.russiadiscovery.ru/news/")
time.sleep(2)

# Открываем "Куда поехать"
where_to_go_button = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Куда поехать')]"))
)
driver.execute_script("arguments[0].scrollIntoView(true);", where_to_go_button)
driver.execute_script("arguments[0].click();", where_to_go_button)
time.sleep(2)


# Получаем информацию
body2 = wait.until(
    EC.presence_of_all_elements_located((By.CLASS_NAME, "d-post-item__body"))
)
print("\n=== КУДА ПОЕХАТЬ ===")

for i in body2:
    title2 = i.find_element(By.CLASS_NAME, "d-post-item__name").text
    intro2 = i.find_element(By.CLASS_NAME, "d-post-item__intro").text
    author2 = i.find_element(By.CLASS_NAME, "d-post-item__writers").text
    date2 = i.find_element(By.CLASS_NAME, "d-post-item__date-value").text
    print(f"{date2}-'{title2}' : {intro2} - {author2}")

# Переходим по ссылке "Куда поехать на 14 Февраля, 23 Февраля и 8 Марта"

wth_holidays_button = wait.until(
    EC.element_to_be_clickable((By.LINK_TEXT, "Куда поехать на 14 Февраля, 23 Февраля и 8 Марта"))
)
driver.execute_script("arguments[0].click();", wth_holidays_button)

# Получаем информацию
holidays = wait.until(
    EC.presence_of_all_elements_located((By.CLASS_NAME, "d-blog__container"))
)
print("\n=== Куда поехать на 14 Февраля, 23 Февраля и 8 Марта ===")

for i in holidays:
    h_title = i.find_element(By.CLASS_NAME, "d-blog__title").text
    h_intro = i.find_element(By.CLASS_NAME, "d-blog__intro").text
    img_element = i.find_element(By.CLASS_NAME, "d-blog__poster-image").find_element(By.TAG_NAME, "img")
    h_poster = img_element.get_attribute("data-src")
    h_article =  i.find_element(By.CLASS_NAME, "d-blog__article").text
    h_text1 = i.find_element(By.CSS_SELECTOR, "#п1 > div > div").text
    h_text2 = i.find_element(By.CSS_SELECTOR, "body > main > article > div > div > div:nth-child(10) > div > div").text
    h_text3 = i.find_element(By.CSS_SELECTOR, "#п2 > div > div").text
    print(f"{h_title}-\n {h_intro}-\n{h_poster}-\n{h_article}-\n{h_text1}\n{h_text2}\n{h_text3}")


# Возвращаемся на исходную страницу
driver.get("https://www.russiadiscovery.ru/")
time.sleep(2)

# Переход во вкладку Туры По Росии
tour_rus_button = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "body > header > div.d-header__content.section > div > div > div.d-header__nav > nav > div > div:nth-child(2) > a"))
)
driver.execute_script("arguments[0].click();", tour_rus_button)


russia_tour =  wait.until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "#tours-catalog-content > div.cat3__list"))
)
print(f"=== Туры по России ===")
tour_items = russia_tour.find_elements(By.CSS_SELECTOR, "div.tour3__list-i")
print(f"=== Найдено туров : {len(tour_items)}===")

for i in tour_items:
    info = i.find_element(By.CSS_SELECTOR, ".__name").text
    values = i.find_element(By.CSS_SELECTOR, ".__left").text
    difficult = i.find_element(By.CSS_SELECTOR, ".__right").text
    price = i.find_element(By.CSS_SELECTOR, ".tour3__list-price > div > div").text

    print(f"{info} - Длительность: {values} - Сложность: {difficult} - Цена:{price}")



driver.quit()