from modeltranslation.translator import register, TranslationOptions
from .models import Service, Project, ProjectImage, SiteSettings


@register(Service)
class ServiceTranslationOptions(TranslationOptions):
    fields = ('title', 'description')


@register(Project)
class ProjectTranslationOptions(TranslationOptions):
    fields = ('title', 'short_description', 'description', 'seo_title', 'seo_description')


@register(ProjectImage)
class ProjectImageTranslationOptions(TranslationOptions):
    fields = ('alt_text',)


@register(SiteSettings)
class SiteSettingsTranslationOptions(TranslationOptions):
    fields = ('headline', 'tagline', 'about_title', 'about_subtitle', 'about', 'seo_title', 'seo_description')