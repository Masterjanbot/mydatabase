from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone

User = get_user_model()


class ChatSession(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='chat_sessions')
    session_id = models.CharField(max_length=100, unique=True)
    title = models.CharField(max_length=200, default="New Chat")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-updated_at']

    def __str__(self):
        return f"Chat {self.session_id} - {self.user.username}"

    @property
    def message_count(self):
        return self.messages.count()


class ChatMessage(models.Model):
    MESSAGE_TYPES = [
        ('user', 'User'),
        ('ai', 'AI Assistant'),
    ]

    session = models.ForeignKey(ChatSession, on_delete=models.CASCADE, related_name='messages')
    message_type = models.CharField(max_length=10, choices=MESSAGE_TYPES)
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    
    # Additional metadata for AI responses
    response_time = models.FloatField(null=True, blank=True)  # in seconds
    tokens_used = models.IntegerField(null=True, blank=True)
    model_used = models.CharField(max_length=50, default='gpt-3.5-turbo')

    class Meta:
        ordering = ['timestamp']

    def __str__(self):
        return f"{self.get_message_type_display()}: {self.content[:50]}..."


class ChatAnalytics(models.Model):
    date = models.DateField(unique=True)
    total_sessions = models.IntegerField(default=0)
    total_messages = models.IntegerField(default=0)
    total_users = models.IntegerField(default=0)
    average_session_length = models.FloatField(default=0)  # in minutes
    most_common_topics = models.JSONField(default=dict, blank=True)
    
    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"Chat Analytics for {self.date}"
