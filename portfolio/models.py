from django.db import models
from django.utils.translation import gettext_lazy as _


class Service(models.Model):
    title = models.CharField('Название услуги', max_length=200)
    description = models.TextField('Описание')
    icon = models.CharField('Иконка', max_length=100, blank=True)
    price_from = models.DecimalField('Стоимость от (₪)', max_digits=10, decimal_places=2, null=True, blank=True)
    is_active = models.BooleanField('Активна', default=True)
    order = models.PositiveIntegerField('Порядок отображения', default=0)

    class Meta:
        verbose_name = 'Услуга'
        verbose_name_plural = 'Услуги'
        ordering = ['order', 'id']

    def __str__(self):
        return self.title


class Project(models.Model):

    class Category(models.TextChoices):
        LANDING = 'landing', _('Landing Page')
        CORPORATE = 'corporate', _('Corporate Website')
        ECOMMERCE = 'ecommerce', _('E-commerce')
        WEB_APP = 'web_app', _('Web Application')
        AUTOMATION = 'automation', _('Automation')
        OTHER = 'other', _('Other')

    title = models.CharField('Название проекта', max_length=200)
    slug = models.SlugField('URL проекта', max_length=200, unique=True)
    category = models.CharField('Категория', max_length=30, choices=Category.choices)
    short_description = models.CharField('Краткое описание', max_length=300)
    description = models.TextField('Полное описание')
    image = models.ImageField('Обложка проекта', upload_to='projects/covers/')
    technologies = models.CharField('Технологии', max_length=300, blank=True)
    website_url = models.URLField('Ссылка на сайт', blank=True)
    github_url = models.URLField('Ссылка на GitHub', blank=True)
    seo_title = models.CharField('SEO-заголовок', max_length=70, blank=True)
    seo_description = models.CharField('SEO-описание', max_length=160, blank=True)
    is_featured = models.BooleanField('На главной странице', default=False)
    is_published = models.BooleanField('Опубликован', default=False)
    order = models.PositiveIntegerField('Порядок отображения', default=0)
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    updated_at = models.DateTimeField('Дата обновления', auto_now=True)

    class Meta:
        verbose_name = 'Проект'
        verbose_name_plural = 'Проекты'
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title


class ProjectImage(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='images', verbose_name='Проект')
    image = models.ImageField('Изображение', upload_to='projects/gallery/')
    alt_text = models.CharField('Описание изображения', max_length=200, blank=True)
    order = models.PositiveIntegerField('Порядок отображения', default=0)

    class Meta:
        verbose_name = 'Изображение проекта'
        verbose_name_plural = 'Изображения проектов'
        ordering = ['order', 'id']

    def __str__(self):
        return f'{self.project.title} — {self.id}'


class ContactRequest(models.Model):

    class Status(models.TextChoices):
        NEW = 'new', 'Новая заявка'
        CONTACTED = 'contacted', 'Связались с клиентом'
        DISCUSSION = 'discussion', 'Обсуждение проекта'
        IN_PROGRESS = 'in_progress', 'В работе'
        COMPLETED = 'completed', 'Завершено'
        REJECTED = 'rejected', 'Отказ'

    name = models.CharField('Имя клиента', max_length=150, blank=True)
    email = models.EmailField('Email', blank=True)
    phone = models.CharField('Телефон', max_length=30, blank=True)
    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Услуга')
    message = models.TextField('Сообщение', blank=True)
    status = models.CharField('Статус', max_length=20, choices=Status.choices, default=Status.NEW)
    budget = models.DecimalField('Бюджет (₪)', max_digits=10, decimal_places=2, null=True, blank=True)
    notes = models.TextField('Внутренние заметки', blank=True)
    is_read = models.BooleanField('Прочитано', default=False)
    created_at = models.DateTimeField('Дата заявки', auto_now_add=True)
    updated_at = models.DateTimeField('Дата обновления', auto_now=True)

    class Meta:
        verbose_name = 'Заявка клиента'
        verbose_name_plural = 'Заявки клиентов'
        ordering = ['-created_at']

    def __str__(self):
        return self.name or self.phone or self.email or f'Заявка №{self.pk}'


class SiteSettings(models.Model):
    studio_name = models.CharField('Название студии', max_length=100, default='Dariia Studio')
    headline = models.CharField('Главный заголовок', max_length=200)
    tagline = models.CharField('Слоган', max_length=300, blank=True)
    about_title = models.CharField('Заголовок страницы обо мне', max_length=200, blank=True)
    about_subtitle = models.CharField('Подзаголовок страницы обо мне', max_length=200, blank=True)
    about = models.TextField('Обо мне')
    profile_image = models.ImageField('Фотография', upload_to='profile/', blank=True)
    email = models.EmailField('Email')
    phone = models.CharField('Телефон', max_length=30, blank=True)
    whatsapp = models.URLField('WhatsApp', blank=True)
    instagram = models.URLField('Instagram', blank=True)
    facebook = models.URLField('Facebook', blank=True)
    linkedin = models.URLField('LinkedIn', blank=True)
    github = models.URLField('GitHub', blank=True)
    seo_title = models.CharField('SEO-заголовок', max_length=70, blank=True)
    seo_description = models.CharField('SEO-описание', max_length=160, blank=True)

    class Meta:
        verbose_name = 'Настройки сайта'
        verbose_name_plural = 'Настройки сайта'

    def __str__(self):
        return self.studio_name