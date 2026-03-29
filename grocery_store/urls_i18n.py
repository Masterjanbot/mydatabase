from django.conf.urls.i18n import i18n_patterns
from django.urls import path, include

urlpatterns = [
    path('i18n/', include('django.conf.urls.i18n')),
]

urlpatterns += i18n_patterns(
    path('', include('dashboard.urls')),
    path('products/', include('products.urls')),
    path('users/', include('users.urls')),
    path('ai-chat/', include('ai_chat.urls')),
)
