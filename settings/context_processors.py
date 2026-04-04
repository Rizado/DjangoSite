from .models import SiteSettings

def site_settings(request):
    settings_dict = {}
    for setting in SiteSettings.objects.all():
        settings_dict[setting.setting_name] = setting.setting_value
    return {'site': settings_dict}
