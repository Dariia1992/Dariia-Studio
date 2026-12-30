from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from .models import Project


class StaticViewSitemap(Sitemap):
    i18n = True
    alternates = True

    def items(self):
        return [
            'portfolio:home',
            'portfolio:about',
            'portfolio:services',
            'portfolio:projects',
            'portfolio:contact',
            'portfolio:privacy_policy',
        ]

    def location(self, item):
        return reverse(item)


class ProjectSitemap(Sitemap):
    i18n = True
    alternates = True

    def items(self):
        return Project.objects.filter(is_published=True)

    def lastmod(self, obj):
        return obj.updated_at

    def location(self, obj):
        return reverse('portfolio:project_detail', kwargs={'slug': obj.slug})