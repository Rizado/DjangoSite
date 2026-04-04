from django.contrib import admin
from .models import SiteSettings, SettingsSections
from .forms import SiteSettingsForm
from django.urls import reverse, path
from django.utils.html import format_html
from django.shortcuts import redirect

class SettingsDashboard(admin.AdminSite):
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('settings/', self.admin_view(self.settings_dashboard), name='settings-dashboard'),
        ]
        return custom_urls + urls

    def settings_dashboard(self, request):
        return redirect('/admin/settings/')

@admin.register(SettingsSections)
class SettingsSectionsAdmin(admin.ModelAdmin):
    list_display = ('section_name',)
    list_filter = ('section_name',)

    def edit_link(self, obj):
        url = reverse('settings:edit_section', args=[obj.section_slug])
        return format_html('<a href="{}" class="button">Редактировать настройки</a>', url)
    edit_link.short_description = 'Действия'

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    form = SiteSettingsForm
    list_display = ('setting_name', 'setting_value', 'setting_section')
    list_filter = ('setting_section', 'setting_name')
    search_fields = ('setting_name', 'setting_value')
