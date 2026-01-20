from django import forms
from .models import Mahasiswa, Jurusan, Dosen, MataKuliah


class MahasiswaForm(forms.ModelForm):
    class Meta:
        model = Mahasiswa
        fields = ['nama', 'npm', 'email', 'jurusan', 'photo', 'tanggal_lahir', 
                  'jenis_kelamin', 'no_hp', 'alamat', 'status']
        widgets = {
            'nama': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan nama lengkap'}),
            'npm': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan NPM'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan email'}),
            'jurusan': forms.Select(attrs={'class': 'form-select'}),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
            'tanggal_lahir': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'jenis_kelamin': forms.Select(attrs={'class': 'form-select'}),
            'no_hp': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Contoh: 08123456789'}),
            'alamat': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Masukkan alamat lengkap'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }


class JurusanForm(forms.ModelForm):
    class Meta:
        model = Jurusan
        fields = ['nama', 'kontak', 'alamat']
        widgets = {
            'nama': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan nama jurusan'}),
            'kontak': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan nomor kontak'}),
            'alamat': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Masukkan alamat lengkap'}),
        }


class DosenForm(forms.ModelForm):
    class Meta:
        model = Dosen
        fields = ['nama', 'nidn', 'email', 'no_hp', 'alamat', 'homebase']
        widgets = {
            'nama': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan nama lengkap'}),
            'nidn': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan NIDN'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan email'}),
            'no_hp': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Contoh: 08123456789'}),
            'alamat': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Masukkan alamat lengkap'}),
            'homebase': forms.Select(attrs={'class': 'form-select'}),
        }


class MataKuliahForm(forms.ModelForm):
    class Meta:
        model = MataKuliah
        fields = ['nama_mk', 'kode_mk', 'sks', 'semester', 'dosen_mk', 'mhs_mk']
        widgets = {
            'nama_mk': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan nama mata kuliah'}),
            'kode_mk': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Contoh: TIF101'}),
            'sks': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan jumlah SKS', 'min': '1', 'max': '6'}),
            'semester': forms.Select(attrs={'class': 'form-select'}),
            'dosen_mk': forms.Select(attrs={'class': 'form-select'}),
            'mhs_mk': forms.SelectMultiple(attrs={'class': 'form-select', 'size': '8'}),
        }

