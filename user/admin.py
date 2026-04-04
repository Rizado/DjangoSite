from django.contrib import admin
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'location', 'birthday')
    search_fields = ('username', 'email', 'location')
    prepopulated_fields = {'user_slug': ('username',)}
    exclude = ('password', 'last_login', 'date_joined')
