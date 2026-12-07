from django.contrib import admin
from django.urls import path
from main import views
from students import views as students_views  # <-- добавили импорт

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('about/', students_views.about, name='about'),  # <-- добавили маршрут
]
