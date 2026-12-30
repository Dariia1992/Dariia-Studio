import logging
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.http import HttpResponse
from django.utils import timezone
from django.utils.translation import gettext as _

from .models import Service, Project, SiteSettings
from .forms import ContactRequestForm


logger = logging.getLogger(__name__)


# ==================== HOME ====================

def home(request):
    services = Service.objects.filter(is_active=True)
    projects = Project.objects.filter(is_published=True, is_featured=True)
    return render(request, 'portfolio/home.html', {'services': services, 'projects': projects})


# ==================== THE STUDIO ====================

def about(request):
    return render(request, 'portfolio/about.html')


# ==================== SERVICES ====================

def services(request):
    services = Service.objects.filter(is_active=True)
    return render(request, 'portfolio/services.html', {'services': services})


# ==================== PROJECTS ====================

def projects(request):
    projects = Project.objects.filter(is_published=True)
    return render(request, 'portfolio/projects.html', {'projects': projects})


# ==================== PROJECT DETAIL ====================

def project_detail(request, slug):
    project = get_object_or_404(Project.objects.prefetch_related('images'), slug=slug, is_published=True)
    return render(request, 'portfolio/project_detail.html', {'project': project})


# ==================== CONTACT ====================

def contact(request):
    form = ContactRequestForm(request.POST if request.method == 'POST' else None)

    if request.method == 'POST' and form.is_valid():
        contact_request = form.save()
        notify_new_request(contact_request)
        messages.success(request, _('Thank you! Your request has been sent successfully.'))
        return redirect('portfolio:contact')

    return render(request, 'portfolio/contact.html', {'form': form})


# ==================== PRIVACY POLICY ====================

def privacy_policy(request):
    return render(request, 'portfolio/privacy_policy.html')


# ==================== EMAIL NOTIFICATIONS ====================

def notify_new_request(contact_request):
    site_settings = SiteSettings.objects.first()

    if not site_settings or not site_settings.email:
        return

    subject = f'Новая заявка | Dariia Studio #{contact_request.pk}'
    created_at = timezone.localtime(contact_request.created_at).strftime('%d.%m.%Y %H:%M')

    message = (
        f'Новая заявка с сайта Dariia Studio\n\n'
        f'Номер заявки: #{contact_request.pk}\n'
        f'Телефон: {contact_request.phone or "Не указан"}\n'
        f'Email: {contact_request.email or "Не указан"}\n'
        f'Дата: {created_at}\n\n'
        f'Клиент ожидает обратной связи.'
    )

    try:
        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [site_settings.email], fail_silently=False)
    except Exception:
        logger.exception('Ошибка отправки уведомления о заявке #%s', contact_request.pk)


# ==================== ROBOTS.TXT ====================

def robots_txt(request):
    sitemap_url = request.build_absolute_uri('/sitemap.xml')

    content = (
        'User-agent: *\n'
        'Disallow: /admin/\n'
        'Disallow: /i18n/\n'
        'Allow: /\n'
        f'Sitemap: {sitemap_url}\n'
    )

    return HttpResponse(content, content_type='text/plain')