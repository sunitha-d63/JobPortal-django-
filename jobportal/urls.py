from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('', views.job_list, name='job_list'),
    path('job/<int:job_id>/', views.job_detail, name='job_detail'),
    path('job/post/', views.post_job, name='post_job'),
    path('job/<int:job_id>/apply/', views.apply_job, name='apply_job'),
    path('job/<int:job_id>/applicants/', views.applicant_list, name='applicant_list'),
    path('dashboard/', views.seeker_dashboard, name='seeker_dashboard'),
    path('applicant/<int:applicant_id>/shortlist/', views.shortlist_applicant, name='shortlist_applicant'),
]
