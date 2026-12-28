from django.utils import translation
from django.middleware.locale import LocaleMiddleware
from urllib.parse import urlsplit


class SiteLocaleMiddleware(LocaleMiddleware):
    def process_request(self, request):
        super().process_request(request)

        if request.path_info.startswith('/admin/'):
            translation.activate('ru')
            request.LANGUAGE_CODE = 'ru'

        elif request.path_info == '/i18n/setlang/' and request.method == 'POST':
            next_path = urlsplit(request.POST.get('next', '/')).path
            language = translation.get_language_from_path(next_path) or 'en'
            translation.activate(language)
            request.LANGUAGE_CODE = language