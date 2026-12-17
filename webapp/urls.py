from django.urls import path
from . import views

urlpatterns = [
    path('', views.home,name='home'),
    path('aboutus/', views.aboutus, name='aboutus'),
    path('branch/', views.branches, name='branch'),
    path('gallery/', views.gallery, name='gallery'),
    path('noticeboard/', views.noticeboard, name='noticeboard'),
    path("contact/", views.contact, name="contact"),
    path("register/", views.register, name="register"),
    path("loginform/", views.loginform, name="loginform"),

     # Student Dashboard
    path('student/dashboard/', views.student_dashboard, name='student_dashboard'),
    path('student/profile/', views.student_profile, name='student_profile'),
    path("student/branch/", views. student_branch, name="student_branch"),
    path('student/attendance/',views.student_attendance,name='student_attendance'),
    path('attendance', views.student_attendance),
    
    path('student/marks/', views.student_marks, name='student_marks'),
    path('student/fee/', views.student_fee, name='student_fee'),
    path('student/hostelfee/', views.student_hostelfee, name='student_hostelfee'),
    path('student/notice/', views.student_notice, name='student_notice'),
    path('student/logout/', views.student_logout, name='student_logout'),
]
    
