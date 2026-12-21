from django.contrib import admin
from django.urls import include, path

from .views import registration

urlpatterns = [
    path('admin/', admin.site.urls),
    path(
        'auth/registration/',
        registration,
        name='registration'
    ),
    path('auth/', include('django.contrib.auth.urls')),
    path(
        'pages/',
        include('pages.urls', namespace='pages')
    ),
    path(
        '',
        include('blog.urls', namespace='blog')
    ),
]

handler403 = 'pages.views.handler403'
handler404 = 'pages.views.handler404'
handler500 = 'pages.views.handler500'