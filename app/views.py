from django.shortcuts import render
from django.http import JsonResponse
import platform, sys, os
from datetime import datetime


def dashboard(request):
    context = {
        'app_name': 'PyK8s Dashboard',
        'version': '1.0.0',
    }
    return render(request, 'app/dashboard.html', context)


def api_status(request):
    return JsonResponse({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'python_version': sys.version,
        'platform': platform.system(),
        'hostname': os.environ.get('HOSTNAME', 'localhost'),
        'environment': os.environ.get('APP_ENV', 'development'),
    })
