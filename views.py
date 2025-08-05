from django.shortcuts import render
from listings.models import Listing
from realtors.models import Realtor
from blog.models import BlogPost  # ✅ Correct import

from listings.choices import bedroom_choices, price_choices, state_choices

# ✅ Unified index function
def index(request):
    listings = Listing.objects.order_by('-list_date').filter(is_published=True)[:3]
    blogs = BlogPost.objects.all().order_by('-created_at')[:3]

    context = {
        'listings': listings,
        'blogs': blogs,
        'bedroom_choices': bedroom_choices,
        'state_choices': state_choices,
        'price_choices': price_choices,
        'blogs': blogs,
    }
    return render(request, 'pages/index.html', context)

# ✅ Restore the about function
def about(request):
    realtors = Realtor.objects.order_by('-hire_date')
    mvp_realtors = Realtor.objects.filter(is_mvp=True)

    context = {
        'realtors': realtors,
        'mvp_realtors': mvp_realtors
    }
    return render(request, 'pages/about.html', context)
