from django.shortcuts import render, get_object_or_404
from django.views.generic import TemplateView, ListView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.utils import timezone
import uuid
from .models import ChatSession, ChatMessage


class ChatView(LoginRequiredMixin, TemplateView):
    template_name = 'ai_chat/chat.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['sessions'] = ChatSession.objects.filter(user=self.request.user, is_active=True)
        return context


class ChatSessionView(LoginRequiredMixin, TemplateView):
    template_name = 'ai_chat/chat_session.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        session_id = kwargs.get('session_id')
        context['session'] = get_object_or_404(ChatSession, session_id=session_id, user=self.request.user)
        context['messages'] = context['session'].messages.all()
        return context


class SendMessageView(LoginRequiredMixin, CreateView):
    model = ChatMessage
    
    def post(self, request, *args, **kwargs):
        message = request.POST.get('message', '')
        session_id = request.POST.get('session_id', '')
        
        if not session_id:
            session = ChatSession.objects.create(
                user=request.user,
                session_id=str(uuid.uuid4()),
                title=message[:50] + '...' if len(message) > 50 else message
            )
        else:
            session = get_object_or_404(ChatSession, session_id=session_id, user=request.user)
        
        # Save user message
        user_message = ChatMessage.objects.create(
            session=session,
            message_type='user',
            content=message
        )
        
        # Generate AI response (mock for now)
        ai_response = self.generate_ai_response(message)
        
        ai_message = ChatMessage.objects.create(
            session=session,
            message_type='ai',
            content=ai_response,
            response_time=1.5,  # Mock response time
            tokens_used=150     # Mock token usage
        )
        
        session.updated_at = timezone.now()
        session.save()
        
        return JsonResponse({
            'success': True,
            'ai_response': ai_response,
            'message_id': ai_message.id
        })
    
    def generate_ai_response(self, message):
        # Mock AI response - in production, integrate with real AI service
        responses = [
            "I understand your question about the grocery store. Let me help you with that.",
            "Based on our sales data, I can provide you with insights about that product.",
            "That's an interesting question. Let me check our inventory for you.",
            "I can help you analyze the sales trends for that category.",
        ]
        return responses[hash(message) % len(responses)]


class ChatHistoryView(LoginRequiredMixin, ListView):
    model = ChatSession
    template_name = 'ai_chat/chat_history.html'
    context_object_name = 'sessions'
    
    def get_queryset(self):
        return ChatSession.objects.filter(user=self.request.user).order_by('-updated_at')
