from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.project_list, name='index'),
    path('profile/', views.profile, name='profile'), # новый адрес: /profile/
    path('upload/', views.upload_project, name='upload_project'),
    path('signup/', views.signup, name='signup'),
    path('<int:pk>/', views.project_detail, name='project_detail'),
    path('<int:pk>/save/', views.toggle_save_project, name='save_project'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('project/<int:project_pk>/comment/', views.add_comment, name='add_comment'),
    path('users/', views.user_list, name='user_list'),
    path('profile/<str:username>/', views.public_profile, name='public_profile'),
    path('my_projects/', views.my_projects, name="my_projects"),
]