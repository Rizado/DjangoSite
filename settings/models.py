from django.db import models


class SettingsSections(models.Model):
    section_id = models.AutoField(primary_key=True)
    section_name = models.CharField(max_length=50, unique=True, verbose_name='Название')
    section_slug = models.SlugField(max_length=50, unique=True, verbose_name='Слаг')
    section_order = models.IntegerField(default=0, verbose_name='Порядок')

    class Meta:
        db_table = 'settings_sections'
        ordering = ['section_order']
        verbose_name = 'Секция настроек'
        verbose_name_plural = 'Секции настроек'

    def __str__(self):
        return self.section_name


class SiteSettings(models.Model):
    class SettingType(models.TextChoices):
        STR = 'str', 'Строка'
        TEXT = 'text', 'Текст'
        BOOL = 'bool', 'Да/Нет'
        INT = 'int', 'Число (целое)'
        FLOAT = 'float', 'Число (дробное)'
        URL = 'url', 'URL'
        EMAIL = 'email', 'Email'
        JSON = 'json', 'JSON'

    setting_id = models.AutoField(primary_key=True)
    setting_name = models.CharField(max_length=100, unique=True, db_index=True, verbose_name='Ключ')
    setting_value = models.TextField(blank=True, null=True, verbose_name='Значение')
    setting_section = models.ForeignKey(SettingsSections, on_delete=models.PROTECT, related_name='settings', verbose_name='Секция')
    setting_description = models.CharField(max_length=200, blank=True, verbose_name='Описание')
    setting_type = models.CharField(max_length=20, choices=SettingType.choices, default=SettingType.TEXT, verbose_name='Тип')

    class Meta:
        db_table = 'settings'
        ordering = ['setting_section__section_order', 'setting_name']
        verbose_name = 'Настройка'
        verbose_name_plural = 'Настройки'

    def __str__(self):
        return self.setting_name