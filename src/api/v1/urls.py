from django.urls import include, path

urlpatterns = [
    path("actions/", include("api.v1.project.urls")),
    path("user/", include("api.v1.user.urls")),
]
