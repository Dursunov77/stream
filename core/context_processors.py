from streams.models import Stream

def sidebar_data(request):
    # Берем последние 5 живых стримов
    sidebar_streams = Stream.objects.filter(is_live=True).order_by('-created_at')[:10]
    return {
        'sidebar_streams': sidebar_streams
    }