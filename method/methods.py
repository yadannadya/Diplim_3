import requests
import curl
import allure

class Methods:
      
   @staticmethod 
   @allure.step('Создать пользователя')
   def register_user(body):
      return requests.post(curl.register_user, json=body)

   @staticmethod 
   @allure.step('Удалить пользователя')
   def delete_user(token):
      return requests.delete(f"{curl.delete_user}", headers={'Authorization': token})



   
   
      