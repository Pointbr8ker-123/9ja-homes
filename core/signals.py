from django.contrib.auth.signals import user_logged_in, user_logged_out
from django.dispatch import receiver
from django.contrib import messages

@receiver(user_logged_in)
def user_logged_in_message(sender, request, user, **kwargs):
    messages.success(request, f'Welcome, {user.username}! You have successfully logged in.')

@receiver(user_logged_out)
def user_logged_out_message(sender, request, user, **kwargs):
    messages.success(request, 'Session ended. You have been logged out.')