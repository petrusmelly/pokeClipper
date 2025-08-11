from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import random
import requests as r
from poke_list import poke_list as pl

folder = r"C:\Users\amste\OneDrive\Desktop\pkmnClipper"

run_Poke_Clip = False
run_Poke_Save = False


def poke_Clip():
    driver = webdriver.Chrome()
    driver.get("https://imgur.com/a/all-150-minus-mew-first-gen-pokemon-patterns-released-by-pokemon-company-6emBr7Y")

    try:
        print("Waiting for virtual list element to load.")
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        driver.implicitly_wait(2)
        driver.find_element(By.CLASS_NAME, "loadMore").click()
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        driver.execute_script("window.scrollTo(0, 0);")
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "VirtualList")))
        print("Virtual List located...")
    finally:
        print("Wait over, proceeding with list creation.")


    total_pkmn = 150

    image_url_list = []
    seen = []

    img_div = driver.find_element(By.CSS_SELECTOR, ".VirtualList")

    scroll_By = 2500
    driver.execute_script(f"window.scrollBy(0,{scroll_By});")
    WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.CLASS_NAME, "VirtualList--item")))

    while len(image_url_list) < total_pkmn:
        imgs = img_div.find_elements(By.CSS_SELECTOR, "img.image-placeholder")
        for img in imgs:
            item = img.find_element(By.XPATH, "./ancestor::div[contains(@class,'VirtualList--item')][1]")
            idx = int(item.get_attribute("data-index"))
            if idx not in seen:
                seen.append(idx)
                img_url = img.get_attribute("src")
                image_url_list.append(img_url)
        driver.execute_script(f"window.scrollBy(0,{scroll_By});")
        WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.CLASS_NAME, "VirtualList--item")))


    print(f"Img url list: {image_url_list}")

    with open("pokemon_image_urls.txt", "w", encoding="utf-8") as f:
        for url in image_url_list:
            f.write(url + "\n")

    print("Image URLs saved to pokemon_image_urls.txt")


def poke_Save():
    s = r.Session()
    s.headers.update({
        "User-Agent":"Mozilla/5.0",
        "Referer": "https://imgur.com/"
    })
    poke_number = 0
    for url in pl:
        wait = random.uniform(1, 3.5)
        poke_number += 1
        if poke_number % 10 == 0:
            wait = 10
        time.sleep(wait)
        response = s.get(url)
        if response.status_code == 200:
            print("Response good, proceeding")
        else:
            print(f"Failed to download image. Response code: {response.status_code}")
        file_name = f"{poke_number}.webp"
        with open(file_name, 'wb') as f:
            f.write(response.content)



if run_Poke_Clip:
    poke_Clip()

if run_Poke_Save:
    poke_Save()