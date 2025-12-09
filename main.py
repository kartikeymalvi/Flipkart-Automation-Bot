import os
from dotenv import load_dotenv 
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

#load passwords and usernames etc from .env file 
load_dotenv()

class Flipkart:
  def __init__(self):
    print("Bot is starting now ")
    self.username=os.getenv("FLIPKART_USER")
    self.password=os.getenv("FLIPKART_PASS")
    # installs latest webdriver for chrome
    self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    #maximises the chrome window
    self.driver.maximize_window()
  def open_website(self):
    print("going to flipkart.com")
    self.driver.get("https://www.flipkart.com/account/login?ret=%2F")
    time.sleep(2) #wait for website loading 
  def print_details(self):
    if self.username and self.password:
      print(f"username and password loaded{self.username} and password is *****")
    else:
      print("failed to load username and password from .env file")
  def close(self):
    print("closing browser")
    self.driver.quit()     

#main execution block 
if __name__ =="__main__":
  #create object of the class 
  myobj=Flipkart()
  #calling functions of the class 
  myobj.open_website()
  myobj.print_details()
  myobj.close()
  



