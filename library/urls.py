from django.urls import path, include
from rest_framework.routers import SimpleRouter
from .views import AuthorViewSet, BookViewSet

router = SimpleRouter()
router.register(r'authors', AuthorViewSet)
router.register(r'books', BookViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
