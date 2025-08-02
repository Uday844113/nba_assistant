from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path("ask/", views.ask_question, name="ask_question"),
    path('admin/', admin.site.urls),
    path('', include('assistant.urls')),
]
