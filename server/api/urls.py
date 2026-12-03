from django.urls import path
from . import views
urlpatterns = [
    path("dealers/", views.dealers),
    path("dealers/<int:dealer_id>/", views.dealer_detail),
    path("dealers/<int:dealer_id>/reviews/", views.dealer_reviews),
    path("register/", views.register),
    path("login/", views.login_user),
    path("logout/", views.logout_user),
    path("reviews/", views.create_review),
    path("carmakes/", views.car_makes),
    path("analyze/", views.analyze_review),
]
