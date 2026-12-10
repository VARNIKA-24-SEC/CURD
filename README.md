# Ex08 CAMU Schedule using Bootstrap
## Date:17/10/2026

## AIM:
To design a responsive and visually appealing CAMU Schedule using Bootstrap.

## DESIGN STEPS:

### Step 1:
Clone the repository from GitHub.

### Step 2:
Create Django Admin project.

### Step 3:
Create a New App under the Django Admin project.

### Step 4:
Add the Bootstrap CDN link inside the ```<head>``` section.

### Step 5:
Insert a table element with Bootstrap table classes.

### Step 6:
Construct the complete table.

### Step 7:
Add a header/footer displaying copyright information.

### Step 8:
Publish the website in the LocalHost.

## PROGRAM :
## HTML Program
~~~
<!DOCTYPE html>
<html>
<head>
    <title>FWAD Project</title>
</head>
<body>

    <h1 align="center">Churn Rate Calculator</h1>
    <br>

    <h2 align="center">Varnika S S (26013378)</h2>

    <form method="post">
        {% csrf_token %}

        <label>Initial Customers Count:</label>
        <input type="number" name="InitCust" value="{{ICC}}">
        <br><br>

        <label>Customers Lost Count:</label>
        <input type="number" name="CustLost" value="{{CLC}}">
        <br><br>

        <input type="submit" value="Calculate">
        <br><br>

        <label><b>Churn Rate:</b></label>
        <input type="text" value="{{churn_rate}}" readonly>
    </form>

</body>
</html>
~~~
## Python Program:
from django.shortcuts import render

def Churn_rate(request):

    ICC = ''
    CLC = ''
    churn_rate = ''
    error = ''

    if request.method == 'POST':

        try:
            ICC = int(request.POST.get('InitCust', '0'))
            CLC = int(request.POST.get('CustLost', '0'))

            if ICC > 0 and 0 <= CLC <= ICC:
                churn_rate = round((CLC * 100) / ICC, 2)
                print("Customers Lost Count =", CLC)
                print("Initial Customers Count =", ICC)
                print("Churn Rate =", churn_rate)

            else:
                error = "Enter valid customer counts."

        except ValueError:
            error = "Enter valid numbers."

    return render(request, 'myapp/math.html', {
        'ICC': ICC,
        'CLC': CLC,
        'churn_rate': churn_rate,
        'error': error
    })
## URL Configuration:
"""
URL configuration for churnproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('', views.Churn_rate, name='Churn_rate'),
]

## OUTPUT:
<img width="1917" height="1020" alt="Screenshot 2026-12-10 224906" src="https://github.com/user-attachments/assets/45c67998-d765-4e11-bdd9-0506ca1283bd" />


## RESULT:
A responsive and visually appealing CAMU Schedule web page using Bootstrap is designed successfully.
