# admin.py

from django.contrib import admin
from .models import HomePageImage, HeroImage, UserAvatar, Logo, BackgroundImage, AnniversaryImage, BannerImage, BusinessIllustration
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import UserProfile, MissionVision, LoginImage, RegisterImage, KnowledgeImage, BlogPost, GalleryImage
from django.utils.html import format_html
from django.utils.safestring import mark_safe



@admin.register(HomePageImage)
class HomePageImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_active', 'order', 'created_at']
    list_filter = ['is_active', 'created_at']
    list_editable = ['is_active', 'order']
    search_fields = ['title']
    ordering = ['order', '-created_at']

@admin.register(HeroImage)
class HeroImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_active']
    list_filter = ['is_active']
    list_editable = ['is_active']
    search_fields = ['title']

@admin.register(UserAvatar)
class UserAvatarAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_featured']
    list_filter = ['is_featured']
    list_editable = ['is_featured']
    search_fields = ['name']

@admin.register(Logo)
class LogoAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_main_logo']
    list_filter = ['is_main_logo']
    list_editable = ['is_main_logo']
    search_fields = ['name']

@admin.register(BackgroundImage)
class BackgroundImageAdmin(admin.ModelAdmin):
    list_display = ['name', 'page', 'is_active', 'opacity']
    list_filter = ['page', 'is_active']
    list_editable = ['is_active', 'opacity']
    search_fields = ['name']


@admin.register(AnniversaryImage)
class AnniversaryImageAdmin(admin.ModelAdmin):
    list_display = ['alt_text', 'image']
    search_fields = ['alt_text']

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'profile_picture']


class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    verbose_name_plural = "Profile"


class UserAdmin(BaseUserAdmin):
    inlines = (UserProfileInline,)

    # Show profile pic thumbnail in list
    def profile_pic(self, obj):
        if obj.userprofile.profile_picture:
            return f'<img src="{obj.userprofile.profile_picture.url}" width="40" height="40" style="border-radius:50%;" />'
        return "—"
    profile_pic.allow_tags = True
    profile_pic.short_description = "Profile Picture"

    list_display = ("username", "email", "first_name", "last_name", "is_staff", "profile_pic")


# Unregister original User admin and register new one
admin.site.unregister(User)
admin.site.register(User, UserAdmin)



@admin.register(MissionVision)
class MissionVisionAdmin(admin.ModelAdmin):
    list_display = ("title", "description")
    search_fields = ("title",)

@admin.register(BusinessIllustration)
class BusinessIllustrationAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['title']


@admin.register(LoginImage)
class LoginImageAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "image"]
    search_fields = ["title"]

@admin.register(RegisterImage)
class RegisterImageAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "image"]
    search_fields = ["title"]


@admin.register(KnowledgeImage)
class KnowledgeImageAdmin(admin.ModelAdmin):
    list_display = ('id', 'alt_text', 'image')   # show fields in list view
    search_fields = ('alt_text',)  

@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'published_date', 'read_time')
    list_filter = ('category', 'published_date')
    search_fields = ('title', 'description')

@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ["id", "alt_text", "image"]