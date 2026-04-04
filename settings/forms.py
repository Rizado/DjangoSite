from django import forms
from .models import SiteSettings, SettingsSections

class SiteSettingsForm(forms.ModelForm):
    class Meta:
        model = SiteSettings
        fields = ['setting_name', 'setting_value', 'setting_section', 'setting_description', 'setting_type']
        widgets = {
            'setting_name': forms.TextInput(attrs={'class': 'form-control'}),
            'setting_value': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'setting_section': forms.Select(attrs={'class': 'form-control'}),
            'setting_description': forms.TextInput(attrs={'class': 'form-control'}),
            'setting_type': forms.Select(attrs={'class': 'form-control'}),
        }

class SectionSettingsForm(forms.Form):

    def __init__(self, *args, **kwargs):
        section = kwargs.pop('section', None)
        super().__init__(*args, **kwargs)

        if section:
            settings = SiteSettings.objects.filter(setting_section=section).order_by('setting_name')
            for s in settings:
                # Выбираем виджет в зависимости от типа
                if s.setting_type == 'bool':
                    widget = forms.CheckboxInput()
                    initial = s.setting_value.lower() in ('true', '1', 'yes')
                elif s.setting_type == 'int':
                    widget = forms.NumberInput()
                    initial = int(s.setting_value) if s.setting_value else 0
                elif s.setting_type == 'float':
                    widget = forms.NumberInput(attrs={'step': '0.01'})
                    initial = float(s.setting_value) if s.setting_value else 0.0
                elif s.setting_type == 'url':
                    widget = forms.URLInput()
                    initial = s.setting_value
                elif s.setting_type == 'email':
                    widget = forms.EmailInput()
                    initial = s.setting_value
                elif s.setting_type == 'json':
                    widget = forms.Textarea(attrs={'rows': 4, 'class': 'font-monospace'})
                    initial = s.setting_value
                else:  # text
                    widget = forms.Textarea(attrs={'rows': 3}) if '\n' in (s.setting_value or '') else forms.TextInput()
                    initial = s.setting_value

                self.fields[s.setting_name] = forms.Field(
                    label=s.setting_description or s.setting_name,
                    widget=widget,
                    initial=initial,
                    required=False
                )