from django.urls import path
from . import views

urlpatterns=[
    path('chat/<int:order_id>/',views.chat , name='chat'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('dashboard/<int:conversation_id>/',views.conversation_datails,name='conversation_datails'),

    path('dashboard/stream/<int:conversation_id>/',views.conversation_stream,name='conversation_stream'),
]

