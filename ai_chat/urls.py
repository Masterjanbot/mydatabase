from django.urls import path
from . import views

app_name = 'ai_chat'

urlpatterns = [
    path('', views.ChatView.as_view(), name='chat'),
    path('api/send/', views.SendMessageView.as_view(), name='send_message'),
    path('api/history/', views.ChatHistoryView.as_view(), name='chat_history'),
    path('session/<str:session_id>/', views.ChatSessionView.as_view(), name='chat_session'),
]
