"""
URL configuration for config project.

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

from django.contrib import admin
from django.urls import path
from todo.views import task_create, task_detail, task_list, task_toggle

urlpatterns = [
    path("admin/", admin.site.urls),
    path("todo/", task_list, name="task_list"),
    path("todo/create/", task_create, name="task_create"),
    path("todo/<int:id>/", task_detail, name="task_detail"),
    path("todo/<int:id>/toggle/", task_toggle, name="task_toggle"),
]