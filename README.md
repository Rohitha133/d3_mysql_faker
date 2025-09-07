Create a project, change directory to that project and create an app
Create templates folder> testapp folder> index.html
Create static folder> css folder> style.css

In settings.py configure the templates file and static file, also provide information regarding database such as:
Database name, username, password

In models.py create a class extending from Model class
Include all the columns required in database in models.py class, specify the datatype also
Command: py manage.py makemigrations
The above command performs conversion of model class to SQL Query
Command: py manage.py migrate
The above command creates table in teh specified database

Create a python file to add data to table, here I used populate.py.
use import statements and environment path from wsgi.py and paste in populate.py
import faker, random...
from testapp.models import <name of model class>
Use Faker module to generate fake data
Here I created two functions: phonenumgen() and populate(n)
Using phonenumgen() generate a 10 digit phone number
Using populate(n) generate fakerollno,fname,fdob etc.. using faker module and then assign fake data to real ones i.e.,
Command: <anme of models class>.objects.get_or_create(rollno=frollno,....)
Take User input for number for records,call populate(n)
Command: py populate.py
The above command runs the populate.py file
So now the data is generated and updated to table

Import the defined class in models into the views.py
Define a function in views.py to send data to template file
Can use filter and order by options in views.py function

In index.html code the frontend part which teh end user sees
Display the data from database here in index.html
Include the static file i.e., style.css in index.html and make the front end part stylish

In urls.py include teh url path for displaying student data, mention the path and the function from views.py


Create superuser, so username and password created for admin path. The admin also consists of tables.
Command: py manage.py runserver
The above command is used to run the server, copy the IP address (http://127.0.0.1:8000) paste it in browser and check admin url, login and check tables