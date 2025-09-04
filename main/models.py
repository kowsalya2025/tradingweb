# models.py

from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class HomePageImage(models.Model):
    """Model for home page images"""
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='homepage_images/')
    alt_text = models.CharField(max_length=200, blank=True)
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)  # For ordering images
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order', '-created_at']
    
    def __str__(self):
        return self.title

class HeroImage(models.Model):
    """Model for main hero/banner images"""
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='hero_images/')
    alt_text = models.CharField(max_length=200, blank=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.title

class UserAvatar(models.Model):
    """Model for user profile images shown on homepage"""
    name = models.CharField(max_length=100)
    avatar = models.ImageField(upload_to='user_avatars/')
    is_featured = models.BooleanField(default=False)  # Show on homepage
    
    def __str__(self):
        return self.name

class Logo(models.Model):
    """Model for logo images"""
    name = models.CharField(max_length=100)
    logo_image = models.ImageField(upload_to='logos/')
    is_main_logo = models.BooleanField(default=False)
    
    def __str__(self):
        return self.name

class BackgroundImage(models.Model):
    """Model for background images"""
    name = models.CharField(max_length=100)
    background_image = models.ImageField(upload_to='backgrounds/')
    page = models.CharField(max_length=50, choices=[
        ('home', 'Home Page'),
        ('about', 'About Page'),
        ('contact', 'Contact Page'),
        ('all', 'All Pages'),
    ], default='home')
    is_active = models.BooleanField(default=True)
    opacity = models.FloatField(default=0.3, help_text="Background opacity (0.1 to 1.0)")
    
    def __str__(self):
        return f"{self.name} - {self.page}"
    

class AnniversaryImage(models.Model):
    image = models.ImageField(upload_to="anniversary/")
    alt_text = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.alt_text or "Anniversary Image"

class BannerImage(models.Model):
    image = models.ImageField(upload_to="banner/")
    alt_text = models.CharField(max_length=250, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.alt_text or "banner Image"


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    profile_picture = models.ImageField(upload_to="profiles/", blank=True, null=True)

    def __str__(self):
        return self.user.username


# 🔹 Auto-create or update UserProfile when a User is created/updated
@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)
    else:
        instance.userprofile.save()


class MissionVision(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to="missions/")
    
    def __str__(self):
        return self.title
    

class BusinessIllustration(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='illustrations/')
    alt_text = models.CharField(max_length=200, help_text="Alternative text for accessibility")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
class LoginImage(models.Model):
    title = models.CharField(max_length=100, blank=True, null=True)
    image = models.ImageField(upload_to="login/")

    def __str__(self):
        return self.title or f"Login Image {self.id}"
    
class RegisterImage(models.Model):
    title = models.CharField(max_length=100, blank=True, null=True)
    image = models.ImageField(upload_to="register/")

    def __str__(self):
        return self.title or f"register Image {self.id}"

class KnowledgeImage(models.Model):
    image = models.ImageField(upload_to="knowledge/")
    alt_text = models.CharField(max_length=150, blank=True)

    def __str__(self):
        return self.alt_text or "Knowledge Image"
    
    

class BlogPost(models.Model):
    CATEGORY_CHOICES = [
        ("Stocks", "Stocks"),
        ("Mutual Funds", "Mutual Funds"),
        ("Personal Finance", "Personal Finance"),
        ("Futures & Options", "Futures & Options"),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to="blogs/")
    read_time = models.CharField(max_length=20)
    published_date = models.DateTimeField(auto_now_add=True) 
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)   # ✅ belongs here

    def __str__(self):
        return self.title
    

class GalleryImage(models.Model):
    title = models.CharField(max_length=100, blank=True, null=True)
    image = models.ImageField(upload_to="gallery/")
    alt_text = models.CharField(max_length=150, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title if self.title else f"Image {self.id}"