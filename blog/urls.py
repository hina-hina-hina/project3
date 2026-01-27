from django.urls import path
from . import views
app_name = "blog"
urlpatterns = [
    path('top', views.top, name='top'),
    path('customer_list', views.customer_list, name='customer_list'),
    path('mail_select', views.mail_select, name='mail_select'),
    path('remind_mail', views.remind_mail, name='remind_mail'),
    path('excess_mail', views.excess_mail, name='excess_mail'),
    path('return_remind_mail', views.return_remind_mail, name='return_remind_mail'),
    path('return_excess_mail', views.return_excess_mail, name='return_excess_mail'),
    path('complete', views.complete, name='complete'),
    path('mail_log', views.mail_log, name='mail_log'),
]