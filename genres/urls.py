
from django.urls import path
from . import views #modelo de importação com os arquivos no mesmo nível


urlpatterns = [
    path('genres/', views.GenreCreateListView.as_view(), name='genre-create-list'),
    path('genres/<int:pk>', views.GenreRetriveUpdateDestroyView.as_view(), name='genre-detail-view'),
]
