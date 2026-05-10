
from .models import Activity

def activity_feed(request):
    return {
        'activities': Activity.objects.all().select_related('user').order_by('-created')[:6]
    }