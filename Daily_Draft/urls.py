"""
URL configuration for Daily_Draft project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from mainapp import views

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('login/', views.login, name='login'),
    path('dashadmin/', views.dash_admin, name = 'dashadmin'),
    path('addadmin/', views.add_admin, name = 'addadmin'),
    path('showadmin/', views.show_admin, name = 'showadmin'),
    path('viewadmin/<int:id>', views.view_admin, name = 'viewadmin'),
    path('editadmin/<int:id>', views.edit_admin, name = 'editadmin'),
    path('deladmin/<int:id>', views.del_admin, name = 'deladmin'),
    path('logoutadmin/', views.logout_admin, name = 'logoutadmin'),
    path('viewall/', views.all_blog, name = 'viewall'),
    path('viewone/<id>', views.one_blog, name = 'viewone'),
    path('aboutus/', views.about, name = 'aboutus'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)