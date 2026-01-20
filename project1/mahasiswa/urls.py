from django.urls import path
from . import views

urlpatterns = [
    # Authentication URLs
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Mahasiswa URLs
    path('', views.mahasiswa_list, name='mahasiswa_list'),
    path('export-excel/', views.export_mahasiswa_excel, name='export_mahasiswa_excel'),
    path('create/', views.mahasiswa_create, name='mahasiswa_create'),
    path('<int:pk>/', views.mahasiswa_detail, name='mahasiswa_detail'),
    path('<int:pk>/edit/', views.mahasiswa_update, name='mahasiswa_update'),
    path('<int:pk>/delete/', views.mahasiswa_delete, name='mahasiswa_delete'),
    
    # Jurusan URLs
    path('jurusan/', views.jurusan_list, name='jurusan_list'),
    path('jurusan/<int:pk>/', views.jurusan_detail, name='jurusan_detail'),
    path('jurusan/create/', views.jurusan_create, name='jurusan_create'),
    path('jurusan/<int:pk>/edit/', views.jurusan_update, name='jurusan_update'),
    path('jurusan/<int:pk>/delete/', views.jurusan_delete, name='jurusan_delete'),
    
    # Dosen URLs
    path('dosen/', views.dosen_list, name='dosen_list'),
    path('dosen/<int:pk>/', views.dosen_detail, name='dosen_detail'),
    path('dosen/create/', views.dosen_create, name='dosen_create'),
    path('dosen/<int:pk>/edit/', views.dosen_update, name='dosen_update'),
    path('dosen/<int:pk>/delete/', views.dosen_delete, name='dosen_delete'),
    
    # MataKuliah URLs
    path('matakuliah/', views.matakuliah_list, name='matakuliah_list'),
    path('matakuliah/<int:pk>/', views.matakuliah_detail, name='matakuliah_detail'),
    path('matakuliah/create/', views.matakuliah_create, name='matakuliah_create'),
    path('matakuliah/<int:pk>/edit/', views.matakuliah_update, name='matakuliah_update'),
    path('matakuliah/<int:pk>/delete/', views.matakuliah_delete, name='matakuliah_delete'),
]
