# context_processors.py

from .models import Logo, BackgroundImage

def global_images(request):
    """
    Context processor to make certain images available globally
    This will be available in ALL templates
    """
    return {
        'main_logo': Logo.objects.filter(is_main_logo=True).first(),
        'global_background': BackgroundImage.objects.filter(is_active=True, page='all').first(),
    }