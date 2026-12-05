from django.db import models

from django.contrib.auth.models import User
from orders.models import Order


class Conversation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE,related_name='coversation')
    order =models.ForeignKey(Order, on_delete=models.CASCADE,related_name='coversation')
    created_at=models.DateTimeField( auto_now_add=True)

    def __str__(self):
        return f'coversatiion #{self.id} - {self.user.username} / order# {self.order.id}'

    @property
    def manager_involved(self):
        return self.agent_logs.filter(event_type='manager').exists()

    @property
    def risk_assessed(self):
        return self.agent_logs.filter(event_type='risk').exists()

class Message(models.Model):
    ROLE_CHOICES = [
        ('user','User'),
        ('assistant','Assistant'),
    ]
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE,related_name='messages')
    role = models.CharField(max_length=50,choices=ROLE_CHOICES)
    content = models.TextField()
    created_at=models.DateTimeField( auto_now_add=True)

    def __str__(self):
        return f'{self.role} - : {self.content[:50]}'

class AgentLog(models.Model):
    EVENT_CHOICES = [
        ('support','Support Agent'),
        ('tool call','Tool Call'),
        ('tool result','Tool Result'),
        ('manager','Manager Agent'),
        ('risk','Risk Agent'),
        ('final','Final Reply'),
    ]
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE,related_name='agent_logs')
    event_type = models.CharField(max_length=50,choices=EVENT_CHOICES)
    message = models.TextField()
    created_at=models.DateTimeField( auto_now_add=True)
    
    def __str__(self):
        return f'[{self.event_type}] - {self.message[:50]}'
    
    


    
