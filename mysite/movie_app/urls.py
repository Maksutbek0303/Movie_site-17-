from .views import (UserProfileViewSet, CountryDetailViewSet, DirectorListViewSet, DirectorDetailViewSet,
                    ActorListViewSet, GenreListViewSet, MovieListView, MovieDetailView,
                    GenreDetailViewSet,RatingViewSet, FavoriteViewSet, FavoriteMovieViewSet,
                    HistoryViewSet, ActorDetailViewSet, CountryListViewSet, RegisterView, CustomLoginView, LogoutView)
from rest_framework import routers
from django.urls import path, include






router = routers.DefaultRouter()
router.register(r'user', UserProfileViewSet,)
router.register('rating', RatingViewSet)
router.register(r'favorite', FavoriteViewSet)
router.register(r'favorite_item', FavoriteMovieViewSet)
router.register(r'history', HistoryViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('movie/', MovieListView.as_view(), name='movie_list'),
    path('movie/<int:pk>/', MovieDetailView.as_view(), name='movie_detail'),
    path('country/', CountryListViewSet.as_view(), name='country_list'),
    path('country/<int:pk>/', CountryDetailViewSet.as_view(), name='country_detail'),
    path('director/', DirectorListViewSet.as_view(), name='director_list'),
    path('director/<int:pk>/', DirectorDetailViewSet.as_view(), name='director_detail'),
    path('actor/', ActorListViewSet.as_view(), name='actor_list'),
    path('actor/<int:pk>/', ActorDetailViewSet.as_view(), name='actor_detail'),
    path('genre/', GenreListViewSet.as_view(), name='genre_list'),
    path('genre/<int:pk>/', GenreDetailViewSet.as_view(), name='genre_detail'),

]
