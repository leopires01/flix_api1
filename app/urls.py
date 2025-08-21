
from django.contrib import admin
from django.urls import path, include 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/', include('genres.urls')),
    path('api/v1/', include('actors.urls')),
    path('api/v1/', include('movies.urls')),
    path('api/v1/', include('reviews.urls')),
    path('api/v1/', include('authentication.urls')), 
]   


# urls fora do padrão REST
#from django.contrib import admin
#from django.urls import path, include
#from genres.views import GenreCreateListView,GenreRetriveUpdateDestroyView
#from actors.views import ActorCreateListView,ActorRetriveUpdateDestroyView
#from movies.views import MovieCreateListView,MovieRetriveUpdateDestroyView  
#from reviews.views import ReviewCreateListView,ReviewRetriveUpdateDestroyView  
    
    #path('genres/',GenreCreateListView.as_view(), name='genre-create-list'),
    #path('genres/<int:pk>',GenreRetriveUpdateDestroyView.as_view(), name='genre-detail-view'),
    
    #path('actors/',ActorCreateListView.as_view(),name='actor-create-list'),
    #path('actors/<int:pk>',ActorRetriveUpdateDestroyView.as_view(),name='actor-detail-view'),
    
    #path('movies/',MovieCreateListView.as_view(), name = 'movie-create-list'),
    #path('movies/<int:pk>',MovieRetriveUpdateDestroyView.as_view(), name = 'movie-detail-view'),

    #path('reviews/',ReviewCreateListView.as_view(), name = 'review-create-list'),
    #path('reviews/<int:pk>',ReviewRetriveUpdateDestroyView.as_view(), name = 'review-detail-view'),


