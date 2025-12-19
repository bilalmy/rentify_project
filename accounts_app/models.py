from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import RegexValidator


#User Model
class User(AbstractUser):
    email = models.EmailField(unique=True)
    phone_number = models.CharField(
        max_length=11,
        validators=[
            RegexValidator(
                regex=r'^\d{11}$',
                message='Phone number must be exactly 11 digits'
            )
        ]
    )
    role_owner = models.BooleanField(default=False)
    
    profile_pic = models.ImageField(
        upload_to='profile/',
        null=True,
        blank=True
    )
    is_admin = models.BooleanField(default=False)
    USERNAME_FIELD = 'username' #username sy login hoga
    REQUIRED_FIELDS = ['email', 'phone_number','is_admin'] #ye poocha jay ga superuser create krny time