

# Register your models here.
from django.contrib import admin
from django.utils.html import format_html
from unfold.admin import ModelAdmin, TabularInline
from unfold.decorators import display
from modeltranslation.admin import TabbedTranslationAdmin, TranslationTabularInline
from import_export import resources
from import_export.admin import ExportMixin
from unfold.contrib.import_export.forms import ExportForm

from .models import Service, Project, ProjectImage, ContactRequest, SiteSettings


# ==================== SERVICES ====================

@admin.register(Service)
class ServiceAdmin(ModelAdmin, TabbedTranslationAdmin):
    list_display = ('title', 'price_from', 'is_active', 'order')
    list_filter = ('is_active',)
    list_editable = ('price_from', 'is_active', 'order')
    search_fields = ('title_ru', 'title_en', 'title_he')
    ordering = ('order',)
    list_per_page = 20


# ==================== PROJECT IMAGES ====================

class ProjectImageInline(TabularInline, TranslationTabularInline):
    model = ProjectImage
    extra = 0
    fields = ('image', 'preview', 'alt_text', 'order')
    readonly_fields = ('preview',)

    @admin.display(description='Предпросмотр')
    def preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width:100px;height:65px;object-fit:cover;border-radius:8px;">', obj.image.url)
        return 'Нет фото'


# ==================== PROJECTS ====================

@admin.register(Project)
class ProjectAdmin(ModelAdmin, TabbedTranslationAdmin):
    list_display = ('preview', 'title', 'category', 'is_published', 'is_featured', 'order', 'created_at')
    list_filter = ('category', 'is_published', 'is_featured', 'created_at')
    list_editable = ('is_published', 'is_featured', 'order')
    search_fields = ('title_ru', 'title_en', 'title_he', 'technologies')
    prepopulated_fields = {'slug': ('title_en',)}
    readonly_fields = ('preview', 'created_at', 'updated_at')
    list_display_links = ('preview', 'title')
    inlines = [ProjectImageInline]
    list_per_page = 20
    save_on_top = True

    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'slug', 'category', 'short_description', 'description'),
        }),
        ('Изображения', {
            'fields': ('image', 'preview'),
        }),
        ('Технологии и ссылки', {
            'fields': ('technologies', 'website_url', 'github_url'),
        }),
        ('SEO', {
            'fields': ('seo_title', 'seo_description'),
            'classes': ('collapse',),
        }),
        ('Публикация', {
            'fields': ('is_published', 'is_featured', 'order'),
        }),
        ('Системная информация', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    @admin.display(description='Обложка')
    def preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width:120px;height:75px;object-fit:cover;border-radius:8px;">', obj.image.url)
        return 'Нет фото'


# ==================== EXPORT ====================

class ContactRequestResource(resources.ModelResource):

    class Meta:
        model = ContactRequest
        fields = ('id', 'name', 'email', 'phone', 'service__title', 'message', 'status', 'budget', 'notes', 'created_at')
        export_order = fields


# ==================== CRM ====================

@admin.register(ContactRequest)
class ContactRequestAdmin(ExportMixin, ModelAdmin):
    resource_classes = [ContactRequestResource]
    export_form_class = ExportForm

    list_display = ('name', 'phone', 'email', 'service', 'status_badge', 'budget', 'is_read', 'created_at')
    list_filter = ('status', 'is_read', 'service', 'created_at')
    list_editable = ('is_read',)
    search_fields = ('name', 'phone', 'email', 'message')
    readonly_fields = ('created_at', 'updated_at')
    list_select_related = ('service',)
    date_hierarchy = 'created_at'
    list_per_page = 25
    save_on_top = True
    actions = ('mark_as_read', 'mark_as_contacted', 'mark_as_completed')

    fieldsets = (
        ('Контактные данные', {
            'fields': ('name', 'email', 'phone'),
        }),
        ('Информация о проекте', {
            'fields': ('service', 'message', 'budget'),
        }),
        ('Управление заявкой', {
            'fields': ('status', 'is_read', 'notes'),
        }),
        ('Системная информация', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    @display(description='Статус', ordering='status', label={
        'new': 'info',
        'contacted': 'warning',
        'discussion': 'warning',
        'in_progress': 'info',
        'completed': 'success',
        'rejected': 'danger',
    })
    def status_badge(self, obj):
        return obj.status, obj.get_status_display()

    @admin.action(description='Отметить как прочитанные')
    def mark_as_read(self, request, queryset):
        updated = queryset.update(is_read=True)
        self.message_user(request, f'Обновлено заявок: {updated}')

    @admin.action(description='Связались с клиентом')
    def mark_as_contacted(self, request, queryset):
        updated = queryset.update(status=ContactRequest.Status.CONTACTED, is_read=True)
        self.message_user(request, f'Обновлено заявок: {updated}')

    @admin.action(description='Отметить как завершённые')
    def mark_as_completed(self, request, queryset):
        updated = queryset.update(status=ContactRequest.Status.COMPLETED, is_read=True)
        self.message_user(request, f'Завершено заявок: {updated}')


# ==================== SITE SETTINGS ====================

@admin.register(SiteSettings)
class SiteSettingsAdmin(ModelAdmin, TabbedTranslationAdmin):
    list_display = ('studio_name', 'email', 'phone')
    save_on_top = True

    fieldsets = (
        ('Информация о студии', {
            'fields': ('studio_name', 'headline', 'tagline', 'about', 'profile_image'),
        }),
        ('Контакты', {
            'fields': ('email', 'phone', 'whatsapp'),
        }),
        ('Социальные сети', {
            'fields': ('instagram', 'facebook', 'linkedin', 'github'),
        }),
        ('SEO', {
            'fields': ('seo_title', 'seo_description'),
        }),
    )

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists() and super().has_add_permission(request)

    def has_delete_permission(self, request, obj=None):
        return False