from django.db import models


class Jurusan(models.Model):
    """Model untuk menyimpan data jurusan beserta kontak dan alamat"""
    nama = models.CharField(max_length=100, unique=True, verbose_name="Nama Jurusan")
    kontak = models.CharField(max_length=50, verbose_name="Nomor Kontak")
    alamat = models.TextField(verbose_name="Alamat Lengkap")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Jurusan"
        verbose_name_plural = "Jurusan"
        ordering = ['nama']

    def __str__(self):
        return self.nama


class Mahasiswa(models.Model):
    JENIS_KELAMIN_CHOICES = [
        ('L', 'Laki-laki'),
        ('P', 'Perempuan'),
    ]
    
    STATUS_CHOICES = [
        ('AKTIF', 'Aktif'),
        ('NON_AKTIF', 'Non-aktif'),
        ('ALUMNI', 'Alumni'),
    ]
    
    # Basic Info
    nama = models.CharField(max_length=100, verbose_name="Nama Lengkap")
    npm = models.CharField(max_length=20, unique=True, verbose_name="NPM")
    email = models.EmailField(verbose_name="Email")
    jurusan = models.ForeignKey(
        Jurusan, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='mahasiswa_list',
        verbose_name="Jurusan"
    )
    
    # Enhanced Profile Fields
    photo = models.ImageField(
        upload_to='mahasiswa_photos/', 
        null=True, 
        blank=True,
        verbose_name="Foto"
    )
    tanggal_lahir = models.DateField(
        null=True, 
        blank=True,
        verbose_name="Tanggal Lahir"
    )
    jenis_kelamin = models.CharField(
        max_length=1, 
        choices=JENIS_KELAMIN_CHOICES,
        null=True,
        blank=True,
        verbose_name="Jenis Kelamin"
    )
    no_hp = models.CharField(
        max_length=20, 
        null=True, 
        blank=True,
        verbose_name="No. HP/WhatsApp"
    )
    alamat = models.TextField(
        null=True, 
        blank=True,
        verbose_name="Alamat Lengkap"
    )
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='AKTIF',
        verbose_name="Status"
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Mahasiswa"
        verbose_name_plural = "Mahasiswa"
        ordering = ['nama']

    def __str__(self):
        return f"{self.nama} ({self.npm})"
    
    @property
    def get_photo_url(self):
        """Return photo URL or default avatar"""
        if self.photo and hasattr(self.photo, 'url'):
            return self.photo.url
        return '/static/images/default_avatar.png'


class Dosen(models.Model):
    """Model untuk menyimpan data dosen"""
    nama = models.CharField(max_length=100, verbose_name="Nama Lengkap")
    nidn = models.CharField(
        max_length=20, 
        unique=True, 
        verbose_name="NIDN",
        help_text="Nomor Induk Dosen Nasional"
    )
    email = models.EmailField(verbose_name="Email")
    no_hp = models.CharField(
        max_length=20, 
        verbose_name="No. HP/WhatsApp"
    )
    alamat = models.TextField(verbose_name="Alamat Lengkap")
    homebase = models.ForeignKey(
        Jurusan,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='dosen_list',
        verbose_name="Homebase (Jurusan)"
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Dosen"
        verbose_name_plural = "Dosen"
        ordering = ['nama']
    
    def __str__(self):
        return f"{self.nama} ({self.nidn})"


class MataKuliah(models.Model):
    """Model untuk menyimpan data mata kuliah"""
    SEMESTER_CHOICES = [
        (1, 'Semester 1'),
        (2, 'Semester 2'),
        (3, 'Semester 3'),
        (4, 'Semester 4'),
        (5, 'Semester 5'),
        (6, 'Semester 6'),
        (7, 'Semester 7'),
        (8, 'Semester 8'),
    ]
    
    nama_mk = models.CharField(
        max_length=150, 
        verbose_name="Nama Mata Kuliah"
    )
    kode_mk = models.CharField(
        max_length=20, 
        unique=True, 
        verbose_name="Kode Mata Kuliah"
    )
    sks = models.IntegerField(
        verbose_name="SKS (Satuan Kredit Semester)",
        help_text="Jumlah SKS mata kuliah"
    )
    semester = models.IntegerField(
        choices=SEMESTER_CHOICES,
        verbose_name="Semester"
    )
    dosen_mk = models.ForeignKey(
        Dosen,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='matakuliah_list',
        verbose_name="Dosen Pengampu"
    )
    mhs_mk = models.ManyToManyField(
        Mahasiswa,
        blank=True,
        related_name='matakuliah_list',
        verbose_name="Mahasiswa yang Mengambil"
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Mata Kuliah"
        verbose_name_plural = "Mata Kuliah"
        ordering = ['semester', 'kode_mk']
    
    def __str__(self):
        return f"{self.kode_mk} - {self.nama_mk}"
    
    @property
    def jumlah_mahasiswa(self):
        """Return total mahasiswa yang mengambil mata kuliah ini"""
        return self.mhs_mk.count()
