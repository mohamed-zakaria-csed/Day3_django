from django.urls import path
from . import views

urlpatterns = [
    path('', views.trainee_index, name='trainee_index_route'), 
    path('enroll/', views.trainee_enrollment, name='trainee_enrollment_route'), 
    path('update/<int:tr_pk>/', views.trainee_update_record, name='trainee_update_route'), 
    path('remove/<int:tr_pk>/', views.trainee_remove, name='trainee_remove_route'),
]