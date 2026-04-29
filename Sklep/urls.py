from django.contrib import admin
from django.urls import path
from Produkty import views   # 🔥 TO NAJWAŻNIEJSZE

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('kategoria/<int:id>/', views.kategoria, name='kategoria'),
    path('produkt/<int:id>/', views.produkt, name='produkt'),
    path('koszyk/', views.koszyk, name='koszyk'),
    path('dodaj/<int:id>/', views.dodaj_do_koszyka, name='dodaj_do_koszyka'),
    path('ulubione/', views.ulubione, name='ulubione_lista'),
    path('ulubione/<int:id>/', views.ulubione, name='ulubione'),
    path('usun-ulubione/<int:id>/', views.usun_z_ulubionych, name='usun_z_ulubionych'),
    path('usun/<int:id>/', views.usun_z_koszyka, name='usun_z_koszyka'),
]