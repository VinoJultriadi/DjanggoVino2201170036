from django.contrib import admin
from .models import Mahasiswa, Jurusan, Dosen, MataKuliah


@admin.register(Jurusan)
class JurusanAdmin(admin.ModelAdmin):
    """Admin configuration untuk model Jurusan"""
    list_display = ('nama', 'kontak', 'alamat')
    search_fields = ('nama', 'kontak')
    list_filter = ('nama',)
    ordering = ('nama',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Informasi Jurusan', {
            'fields': ('nama', 'kontak', 'alamat')
        }),
        ('Timestamp', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Mahasiswa)
class MahasiswaAdmin(admin.ModelAdmin):
    """Admin configuration untuk model Mahasiswa"""
    list_display = ('nama', 'npm', 'email', 'jurusan')
    search_fields = ('nama', 'npm', 'email')
    list_filter = ('jurusan',)
    ordering = ('nama',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Informasi Mahasiswa', {
            'fields': ('nama', 'npm', 'email', 'jurusan')
        }),
        ('Timestamp', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Dosen)
class DosenAdmin(admin.ModelAdmin):
    """Admin configuration untuk model Dosen"""
    list_display = ('nama', 'nidn', 'email', 'no_hp', 'homebase')
    search_fields = ('nama', 'nidn', 'email')
    list_filter = ('homebase',)
    ordering = ('nama',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Informasi Dosen', {
            'fields': ('nama', 'nidn', 'email', 'no_hp', 'alamat', 'homebase')
        }),
        ('Timestamp', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(MataKuliah)
class MataKuliahAdmin(admin.ModelAdmin):
    """Admin configuration untuk model Mata Kuliah"""
    list_display = ('kode_mk', 'nama_mk', 'sks', 'semester', 'dosen_mk')
    search_fields = ('kode_mk', 'nama_mk')
    list_filter = ('semester', 'dosen_mk')
    ordering = ('semester', 'kode_mk')
    readonly_fields = ('created_at', 'updated_at')
    filter_horizontal = ('mhs_mk',)  # For ManyToMany field
    
    fieldsets = (
        ('Informasi Mata Kuliah', {
            'fields': ('nama_mk', 'kode_mk', 'sks', 'semester', 'dosen_mk')
        }),
        ('Mahasiswa', {
            'fields': ('mhs_mk',)
        }),
        ('Timestamp', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
