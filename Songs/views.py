from django.shortcuts import render
from .models import Song
from django.core.paginator import Paginator

# Create your views here.
def index(request):
    songs = Song.objects.all()   # fetch all songs
    paginator = Paginator(songs, 10)  # paginate with 10 songs per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    context = {"page_obj": page_obj}
    return render(request, "index.html", context)