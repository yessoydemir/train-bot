from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import requests

TELEGRAM_TOKEN = "7952501464:AAEZNECfKlr5yEClEoVRFc58X6siy1Q4Sps"
CHAT_ID = "5219163895"

def mesaj_gonder(metin):
    istek_url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(istek_url, json={"chat_id": CHAT_ID, "text": metin})

hedef_saat = input("Hangi saatteki treni takip etmek istiyorsunuz? (Örn: 21:20): ")

options = webdriver.ChromeOptions()
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

driver.get("https://ebilet.tcddtasimacilik.gov.tr/")

print("Açılan Chrome penceresinde rotanızı ve tarihinizi seçip bilet araması yapın.")
input("Bilet listesini ekranda gördükten sonra botu başlatmak için bu terminalde ENTER'a basın...")
print(f"Bot çalışıyor... {hedef_saat} treni 5 dakikada bir kontrol edilecek.")

while True:
    try:
        try:
            yeniden_ara_btn = driver.find_element(By.XPATH, "//*[contains(text(), 'Yeniden Ara')]")
            driver.execute_script("arguments[0].click();", yeniden_ara_btn)
        except:
            ara_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Ara')]")
            driver.execute_script("arguments[0].click();", ara_btn)
        
        time.sleep(8)
        
        try:
            tren_saati_elementi = driver.find_element(By.XPATH, f"//*[contains(text(), '{hedef_saat}')]")
            driver.execute_script("arguments[0].click();", tren_saati_elementi)
            time.sleep(2)
            
            ekonomi_elementi = driver.find_element(By.XPATH, "//*[contains(text(), 'EKONOMİ') or contains(text(), 'Ekonomi')]/..")
            kutu_metni = ekonomi_elementi.text.upper()
            
            if "DOLU" not in kutu_metni:
                mesaj_gonder(f"✅ BİLET BULUNDU! Saat {hedef_saat} treninde EKONOMİ sınıfında yer açıldı. Hemen siteye gir!")
                print(f"Bilet bulundu! {hedef_saat} - EKONOMİ")
                break
            else:
                print(f"{time.strftime('%H:%M:%S')} - {hedef_saat} treninde Ekonomi hala DOLU.")
                
        except Exception as e:
            print(f"Belirtilen saat ({hedef_saat}) veya Ekonomi kutusu bulunamadı.")

    except Exception as e:
        pass
        
    time.sleep(180)