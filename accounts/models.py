from django.db import models
from django.contrib.auth.models import AbstractUser
from .managers import CustomUserManager

class User(AbstractUser):
    # Documentation based Roles:
    USER_TYPE_CHOICES = (
        ('admin', 'Admin/Superuser'), 
        ('hr', 'HR Personnel'),                  # [cite: 12, 17] - Manages hiring & onboarding
        ('candidate', 'Candidate'),              # [cite: 7, 8] - Applies for jobs
        ('interviewer', 'Technical Interviewer'), # [cite: 22, 24] - Takes technical rounds
        ('employee', 'Employee'),                # [cite: 38, 88] - RCM staff/Regular employees
        ('manager', 'Reporting Manager'),        # [cite: 67, 95] - Handles approvals/appraisals
    )

    username = None  # Username field ko remove kar rahe hain
    email = models.EmailField('email address', unique=True)
    
    # User Type Field
    user_type = models.CharField(
        max_length=20, 
        choices=USER_TYPE_CHOICES, 
        default='candidate'
    )
    
    # Phone number is mandatory in forms[cite: 48], so good to keep in User model
    phone_number = models.CharField(max_length=15, blank=True, null=True)

    # Login configuration
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []  # Email & Password ke alawa command line pe kuch nahi maangega

    objects = CustomUserManager()

    def __str__(self):
        return f"{self.email} ({self.user_type})"