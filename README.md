The task was done as instructed. The file format is checked and only csv or excel file can be uploaded. The admin panel has all featured as mentioned in the task. The filter option is done 
for two attributes Category and Status . The search field is made for name, sku and category attributes. 

The setup process is quiet simple ,
first made the virtual environment and installed django. Then a new django project was created named djnago task using command --> kushalacharya@Kushals-MacBook-Air Django_interenship % django-admin startproject django_task

then a djnago app was created as --> python manage.py startapp product

then all requires dependencies are installed , (pandas,djangorestframework)

them in settings.py restframework and product were put in installed apps.

then models.py was created and the views.py where we ipmlement the main logic of taking the data from files and putting in respected columns as predescribed in models.py

then a simple html file upload.html was created in templets folder

then in urls.py the route was implemented as products/upload

screenshots:

<img width="1197" height="371" alt="image" src="https://github.com/user-attachments/assets/81356ae2-01fd-46a4-8786-f2e82c1dcea6" />

<img width="1470" height="718" alt="image" src="https://github.com/user-attachments/assets/1b61a658-5d62-409a-a2d0-d90fb375fbb5" />



