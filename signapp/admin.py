# signapp/admin.py

from django.contrib import admin
from .models import SignUpRegistration

# The @admin.register decorator is a clean way to register your models.
@admin.register(SignUpRegistration)
class SignUpRegistrationAdmin(admin.ModelAdmin):
    """
    Customizes the display of the SignUpRegistration model in the Django admin panel.
    """
    # list_display controls which fields are shown in the main list view.
    list_display = ('username', 'first_name', 'last_name', 'email', 'date_registered')
    
    # search_fields adds a search bar to search by these fields.
    search_fields = ('username', 'first_name', 'last_name', 'email')
    
    # list_filter adds a sidebar to filter results by these fields.
    list_filter = ('gender', 'date_registered')
    
    # readonly_fields makes certain fields non-editable in the admin panel.
    readonly_fields = ('date_registered',)

    # fieldsets group fields together for a more organized detail view.
    fieldsets = (
        ('Account Information', {
            'fields': ('username', 'email')
        }),
        ('Personal Details', {
            'fields': ('first_name', 'last_name', 'gender', 'date_of_birth')
        }),
        ('Password Management', {
            'fields': ('password', 'confirm_password'),
            'description': "Both password fields must match."
        }),
        ('Important Dates', {
            'fields': ('date_registered',)
        }),
    )