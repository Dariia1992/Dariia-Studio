from datetime import date
from django.utils import timezone
from django.db.models import Sum, Count
from django.db.models.functions import TruncMonth
from .models import Service, Project, ContactRequest


def unread_requests_count(request):
    return ContactRequest.objects.filter(is_read=False).count()


def get_monthly_requests():
    today = timezone.localdate()
    months = []

    for offset in range(11, -1, -1):
        year, month = divmod(today.year * 12 + today.month - 1 - offset, 12)
        months.append(date(year, month + 1, 1))

    data = ContactRequest.objects.filter(created_at__date__gte=months[0]).annotate(month=TruncMonth('created_at')).values('month').annotate(total=Count('id')).order_by('month')

    counts = {item['month'].date(): item['total'] for item in data}

    return [{'month': month.strftime('%m.%Y'), 'total': counts.get(month, 0)} for month in months]


def dashboard_callback(request, context):
    requests = ContactRequest.objects.all()

    context.update({
        'total_projects': Project.objects.count(),
        'published_projects': Project.objects.filter(is_published=True).count(),
        'total_services': Service.objects.filter(is_active=True).count(),
        'total_requests': requests.count(),
        'new_requests': requests.filter(status=ContactRequest.Status.NEW).count(),
        'unread_requests': requests.filter(is_read=False).count(),
        'in_progress_requests': requests.filter(status=ContactRequest.Status.IN_PROGRESS).count(),
        'completed_requests': requests.filter(status=ContactRequest.Status.COMPLETED).count(),
        'potential_budget': requests.filter(status__in=['new', 'contacted', 'discussion', 'in_progress']).aggregate(total=Sum('budget'))['total'] or 0,
        'completed_budget': requests.filter(status=ContactRequest.Status.COMPLETED).aggregate(total=Sum('budget'))['total'] or 0,
        'latest_requests': requests.select_related('service').order_by('-created_at')[:5],
        'monthly_requests': get_monthly_requests(),
    })

    return context