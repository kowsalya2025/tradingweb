# views.py

from django.shortcuts import render, redirect
from .models import HomePageImage, HeroImage, UserAvatar, Logo, BackgroundImage, AnniversaryImage, BannerImage, LoginImage
from .models import UserProfile
from django.contrib.auth.decorators import login_required
from .models import MissionVision, BusinessIllustration, KnowledgeImage, BlogPost, GalleryImage
from django.contrib import messages
from .forms import PartnerRegistrationForm
from .forms import LoginForm
from .forms import RegisterForm
from django.contrib.auth import login



def home_view(request):
    """Home page view with all dynamic images"""
    context = {
        # Get active homepage images (limit to 10 as you mentioned)
        'homepage_images': HomePageImage.objects.filter(is_active=True)[:10],
        
        # Get active hero image (usually just one)
        'hero_image': HeroImage.objects.filter(is_active=True).first(),
        
        # Get featured user avatars for the user circle section
        'user_avatars': UserAvatar.objects.filter(is_featured=True)[:5],
        
        # Get main logo
        'main_logo': Logo.objects.filter(is_main_logo=True).first(),

        'background_image': BackgroundImage.objects.filter(
            is_active=True, 
            page__in=['home', 'all']
        ).first(),

        'anniversary_image': AnniversaryImage.objects.first(),

        # ✅ Add your gallery images here
        'images': GalleryImage.objects.all(),
    }

    return render(request, 'home.html', context)


def base_context(request):
    """Context processor for base template elements like logo"""
    return {
        'main_logo': Logo.objects.filter(is_main_logo=True).first(),
    }



@login_required
def profile_view(request):
    # Get or create UserProfile for the logged-in user
    profile, created = UserProfile.objects.get_or_create(user=request.user)

    context = {
        "user": request.user,
        "profile": profile
    }
    return render(request, "profile.html", context)

def about_view(request):
    context = {
        "banner_image": BannerImage.objects.filter(is_active=True).first(),
        "sections": MissionVision.objects.all(),   # ✅ fetch your sections
    }
    return render(request, "about.html", context)


def partner_registration_view(request):
    # Get the illustration for the template
    illustration = BusinessIllustration.objects.filter(is_active=True).first()
    
    if request.method == 'POST':
        form = PartnerRegistrationForm(request.POST)
        if form.is_valid():
            # Process the form data
            name = form.cleaned_data['name']
            phone = form.cleaned_data['phone']
            email = form.cleaned_data['email']
            city = form.cleaned_data['city']
            pincode = form.cleaned_data['pincode']
            
            # Here you can save to database or send OTP
            # For now, just show success message
            messages.success(request, 'OTP sent successfully to your phone!')
            
            # Redirect or handle OTP verification
            return redirect('partner')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PartnerRegistrationForm()
    
    # Prepare context with both form and illustration
    context = {
        'form': form,
        'illustration': illustration,
        # your other context data...
    }
    
    return render(request, 'partner.html', context)

def blog_view(request):
    # Your blog view logic here
    return render(request, 'blog.html')

def login_view(request):
    image = LoginImage.objects.first()  # get the first uploaded image
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]
            # Here you can authenticate user
            if email == "test@example.com" and password == "1234":  # just demo
                messages.success(request, "Login Successful!")
                return redirect("home")  # redirect after login
            else:
                messages.error(request, "Invalid email or password")
    else:
        form = LoginForm()

    return render(request, "login.html", {"form": form, "image": image})


def register_view(request):
    image = LoginImage.objects.first()  # dynamic image from DB

    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()  # create user
            messages.success(request, "Registration successful! You can now login.")
            return redirect("login")  # redirect to login page after register
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form, "image": image})

def blog_view(request, category=None):
    knowledge_image = KnowledgeImage.objects.first()  # get first uploaded image
    
    if category:
        posts = BlogPost.objects.filter(category__iexact=category).order_by('-published_date')
    else:
        posts = BlogPost.objects.all().order_by('-published_date')  # all posts ordered by date
    
    return render(request, "blog.html", {
        "knowledge_image": knowledge_image,
        "active_category": category,
        "posts": posts
    })


