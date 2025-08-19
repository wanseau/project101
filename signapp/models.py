# signapp/models.py

from django.db import models
from django.core.exceptions import ValidationError

class SignUpRegistration(models.Model):
    """
    Model to store user registration information.
    Includes validation to ensure passwords match before saving.
    """
    # Personal Information Fields
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True, help_text="A valid email address.")
    
    # Account Credentials
    username = models.CharField(max_length=255, unique=True, help_text="A unique username.")
    password = models.CharField(max_length=255, help_text="Enter your password.")
    confirm_password = models.CharField(max_length=255, help_text="Confirm your password.")
    
    # Other Details
    date_of_birth = models.DateField()
    date_registered = models.DateTimeField(auto_now_add=True)
    
    # Gender choices to provide a dropdown in the admin panel
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
        ('Prefer not to say', 'Prefer not to say'),
    ]
    gender = models.CharField(max_length=20, choices=GENDER_CHOICES, default="Prefer not to say")

    def clean(self):
        """
        Custom model validation.
        This method is run before saving the model instance to ensure
        that the password and confirm_password fields match.
        """
        super().clean() # It's good practice to call the parent's clean method
        if self.password != self.confirm_password:
            # If passwords do not match, raise a validation error.
            # This error will be displayed in the Django admin interface.
            raise ValidationError("Passwords do not match. Please try again.")

    def save(self, *args, **kwargs):
        """
        Overrides the default save method to run full validation.
        """
        self.full_clean() # This calls the self.clean() method
        super().save(*args, **kwargs)

    def __str__(self):
        """
        Returns a string representation of the model instance,
        which is useful in the Django admin panel and shell.
        """
        return f"{self.first_name} {self.last_name} ({self.username})"