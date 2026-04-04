from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.views.generic import ListView
from django.utils.decorators import method_decorator
from .models import SettingsSections, SiteSettings
from .forms import SectionSettingsForm


class SectionListView(ListView):
    model = SettingsSections
    template_name = 'settings/index.html'
    context_object_name = 'sections'
    ordering = ['section_order']

    @method_decorator(staff_member_required)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

@staff_member_required
def edit_section(request, section_slug):
    section = get_object_or_404(SettingsSections, section_slug=section_slug)
    settings = SiteSettings.objects.filter(setting_section=section).order_by('setting_name')

    if request.method == 'POST':
        form = SectionSettingsForm(request.POST, section=section)
        if form.is_valid():
            for setting in settings:
                if setting.setting_name in form.cleaned_data:
                    value = form.cleaned_data[setting.setting_name]
                    if setting.setting_type == 'bool':
                        value = 'true' if value else 'false'
                    elif setting.setting_type in ('int', 'float', 'json'):
                        value = str(value)
                    setting.setting_value = value
                    setting.save()

            messages.success(request, f'Настройки секции "{section.section_name}" сохранены')
            return redirect('settings:edit_section', section_slug=section.section_slug)
    else:
        form = SectionSettingsForm(section=section)

    sections = SettingsSections.objects.all().order_by('section_order')

    context = {
        'section': section,
        'form': form,
        'sections': sections,
        'title': f'Настройки: {section.section_name}',
    }
    return render(request, 'settings/edit_section.html', context)
