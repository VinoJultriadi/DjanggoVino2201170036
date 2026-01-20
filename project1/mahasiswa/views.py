from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import logout, login, authenticate
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count, Q
from django.http import HttpResponse
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from .models import Mahasiswa, Jurusan, Dosen, MataKuliah
from .forms import MahasiswaForm, JurusanForm, DosenForm, MataKuliahForm


# ==================== AUTHENTICATION ====================

def login_view(request):
    """Custom login view yang redirect ke homepage project setelah login"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Selamat datang, {user.username}!')
            # Redirect ke homepage project
            next_url = request.GET.get('next', '/')
            return redirect(next_url)
        else:
            messages.error(request, 'Username atau password salah!')
    
    return render(request, 'mahasiswa/login.html')


def logout_view(request):
    """View untuk logout user dan redirect ke halaman login"""
    logout(request)
    messages.success(request, 'Anda telah berhasil logout.')
    return redirect('login')



# ==================== HOMEPAGE ====================

@login_required
def homepage(request):
    """View untuk halaman beranda dengan statistik dan quick actions"""
    total_mahasiswa = Mahasiswa.objects.count()
    total_jurusan = Jurusan.objects.count()
    total_dosen = Dosen.objects.count()
    total_matakuliah = MataKuliah.objects.count()
    
    # Statistik per jurusan
    jurusan_stats = Jurusan.objects.annotate(
        jumlah_mahasiswa=Count('mahasiswa_list')
    ).order_by('-jumlah_mahasiswa')
    
    # Mahasiswa terbaru (5 terakhir)
    recent_mahasiswa = Mahasiswa.objects.select_related('jurusan').order_by('-created_at')[:5]
    
    # Dosen terbaru (5 terakhir)
    recent_dosen = Dosen.objects.select_related('homebase').order_by('-created_at')[:5]
    
    # Mata kuliah terbaru (5 terakhir)
    recent_matakuliah = MataKuliah.objects.select_related('dosen_mk').order_by('-created_at')[:5]
    
    context = {
        'total_mahasiswa': total_mahasiswa,
        'total_jurusan': total_jurusan,
        'total_dosen': total_dosen,
        'total_matakuliah': total_matakuliah,
        'jurusan_stats': jurusan_stats,
        'recent_mahasiswa': recent_mahasiswa,
        'recent_dosen': recent_dosen,
        'recent_matakuliah': recent_matakuliah,
        'title': 'Beranda'
    }
    return render(request, 'mahasiswa/homepage.html', context)


# ==================== MAHASISWA VIEWS ====================

@login_required
def mahasiswa_list(request):
    """View untuk menampilkan list semua mahasiswa dengan pagination, search, dan filter"""
    mahasiswa_all = Mahasiswa.objects.select_related('jurusan').all()
    
    # Search
    search_query = request.GET.get('search', '')
    if search_query:
        mahasiswa_all = mahasiswa_all.filter(
            Q(nama__icontains=search_query) |
            Q(npm__icontains=search_query) |
            Q(email__icontains=search_query)
        )
    
    # Filter by jurusan
    jurusan_filter = request.GET.get('jurusan', '')
    if jurusan_filter:
        mahasiswa_all = mahasiswa_all.filter(jurusan_id=jurusan_filter)
    
    # Get all jurusan for filter dropdown
    all_jurusan = Jurusan.objects.all()
    
    # Pagination
    paginator = Paginator(mahasiswa_all, 10)  # 10 items per page
    page_number = request.GET.get('page')
    mahasiswa = paginator.get_page(page_number)
    
    context = {
        'mahasiswa': mahasiswa,
        'all_jurusan': all_jurusan,
        'search_query': search_query,
        'jurusan_filter': jurusan_filter,
        'title': 'Daftar Mahasiswa'
    }
    return render(request, 'mahasiswa/mahasiswa_list.html', context)


@login_required
def export_mahasiswa_excel(request):
    """Export data mahasiswa ke Excel"""
    # Create workbook
    wb = Workbook()
    ws = wb.active
    ws.title = "Data Mahasiswa"
    
    # Header styling
    header_fill = PatternFill(start_color="2c3e50", end_color="2c3e50", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True, size=12)
    
    # Define headers
    headers = ['No', 'NPM', 'Nama', 'Email', 'Jurusan', 'Jenis Kelamin', 'No. HP', 'Tanggal Lahir', 'Status']
    
    # Write headers
    for col, header in enumerate(headers, start=1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # Get data
    mahasiswa_list = Mahasiswa.objects.select_related('jurusan').all()
    
    # Write data
    for row, mhs in enumerate(mahasiswa_list, start=2):
        ws.cell(row=row, column=1, value=row-1)
        ws.cell(row=row, column=2, value=mhs.npm)
        ws.cell(row=row, column=3, value=mhs.nama)
        ws.cell(row=row, column=4, value=mhs.email)
        ws.cell(row=row, column=5, value=mhs.jurusan.nama if mhs.jurusan else '-')
        ws.cell(row=row, column=6, value=mhs.get_jenis_kelamin_display() if mhs.jenis_kelamin else '-')
        ws.cell(row=row, column=7, value=mhs.no_hp if mhs.no_hp else '-')
        ws.cell(row=row, column=8, value=mhs.tanggal_lahir.strftime('%d/%m/%Y') if mhs.tanggal_lahir else '-')
        ws.cell(row=row, column=9, value=mhs.get_status_display())
    
    # Auto-adjust column widths
    for column in ws.columns:
        max_length = 0
        column_letter = column[0].column_letter
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Prepare response
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename=data_mahasiswa.xlsx'
    wb.save(response)
    
    return response


@login_required
def mahasiswa_detail(request, pk):
    """View untuk menampilkan detail mahasiswa"""
    mahasiswa = get_object_or_404(Mahasiswa, pk=pk)
    context = {
        'mahasiswa': mahasiswa,
        'title': f'Detail - {mahasiswa.nama}'
    }
    return render(request, 'mahasiswa/mahasiswa_detail.html', context)


@login_required
def mahasiswa_create(request):
    """View untuk menambah mahasiswa baru"""
    if request.method == 'POST':
        form = MahasiswaForm(request.POST, request.FILES)
        if form.is_valid():
            mahasiswa = form.save()
            messages.success(request, f'Mahasiswa {mahasiswa.nama} berhasil ditambahkan!')
            return redirect('mahasiswa_detail', pk=mahasiswa.pk)
    else:
        form = MahasiswaForm()
    
    context = {
        'form': form,
        'title': 'Tambah Mahasiswa',
        'action': 'Tambah'
    }
    return render(request, 'mahasiswa/mahasiswa_form.html', context)


@login_required
def mahasiswa_update(request, pk):
    """View untuk edit mahasiswa"""
    mahasiswa = get_object_or_404(Mahasiswa, pk=pk)
    
    if request.method == 'POST':
        form = MahasiswaForm(request.POST, request.FILES, instance=mahasiswa)
        if form.is_valid():
            form.save()
            messages.success(request, f'Data {mahasiswa.nama} berhasil diupdate!')
            return redirect('mahasiswa_detail', pk=mahasiswa.pk)
    else:
        form = MahasiswaForm(instance=mahasiswa)
    
    context = {
        'form': form,
        'title': f'Edit - {mahasiswa.nama}',
        'action': 'Update',
        'mahasiswa': mahasiswa
    }
    return render(request, 'mahasiswa/mahasiswa_form.html', context)


@login_required
def mahasiswa_delete(request, pk):
    """View untuk menghapus mahasiswa"""
    mahasiswa = get_object_or_404(Mahasiswa, pk=pk)
    
    if request.method == 'POST':
        nama = mahasiswa.nama
        mahasiswa.delete()
        messages.success(request, f'Mahasiswa {nama} berhasil dihapus!')
        return redirect('mahasiswa_list')
    
    context = {
        'mahasiswa': mahasiswa,
        'title': f'Hapus - {mahasiswa.nama}'
    }
    return render(request, 'mahasiswa/mahasiswa_confirm_delete.html', context)


# ==================== JURUSAN VIEWS ====================

@login_required
def jurusan_list(request):
    """View untuk menampilkan list semua jurusan"""
    jurusan_all = Jurusan.objects.all()
    
    context = {
        'jurusan_list': jurusan_all,
        'title': 'Daftar Jurusan'
    }
    return render(request, 'mahasiswa/jurusan_list.html', context)


@login_required
def jurusan_detail(request, pk):
    """View untuk menampilkan detail jurusan beserta mahasiswa yang terdaftar"""
    jurusan = get_object_or_404(Jurusan, pk=pk)
    mahasiswa_list = jurusan.mahasiswa_list.all()
    
    context = {
        'jurusan': jurusan,
        'mahasiswa_list': mahasiswa_list,
        'title': f'Detail - {jurusan.nama}'
    }
    return render(request, 'mahasiswa/jurusan_detail.html', context)


@login_required
def jurusan_create(request):
    """View untuk menambah jurusan baru"""
    if request.method == 'POST':
        form = JurusanForm(request.POST)
        if form.is_valid():
            jurusan = form.save()
            messages.success(request, f'Jurusan {jurusan.nama} berhasil ditambahkan!')
            return redirect('jurusan_detail', pk=jurusan.pk)
    else:
        form = JurusanForm()
    
    context = {
        'form': form,
        'title': 'Tambah Jurusan',
        'action': 'Tambah'
    }
    return render(request, 'mahasiswa/jurusan_form.html', context)


@login_required
def jurusan_update(request, pk):
    """View untuk edit jurusan"""
    jurusan = get_object_or_404(Jurusan, pk=pk)
    
    if request.method == 'POST':
        form = JurusanForm(request.POST, instance=jurusan)
        if form.is_valid():
            form.save()
            messages.success(request, f'Data {jurusan.nama} berhasil diupdate!')
            return redirect('jurusan_detail', pk=jurusan.pk)
    else:
        form = JurusanForm(instance=jurusan)
    
    context = {
        'form': form,
        'title': f'Edit - {jurusan.nama}',
        'action': 'Update',
        'jurusan': jurusan
    }
    return render(request, 'mahasiswa/jurusan_form.html', context)


@login_required
def jurusan_delete(request, pk):
    """View untuk menghapus jurusan"""
    jurusan = get_object_or_404(Jurusan, pk=pk)
    
    if request.method == 'POST':
        nama = jurusan.nama
        jurusan.delete()
        messages.success(request, f'Jurusan {nama} berhasil dihapus!')
        return redirect('jurusan_list')
    
    context = {
        'jurusan': jurusan,
        'title': f'Hapus - {jurusan.nama}'
    }
    return render(request, 'mahasiswa/jurusan_confirm_delete.html', context)


# ==================== DOSEN VIEWS ====================

@login_required
def dosen_list(request):
    """View untuk menampilkan list semua dosen dengan pagination dan search"""
    dosen_all = Dosen.objects.select_related('homebase').all()
    
    # Search
    search_query = request.GET.get('search', '')
    if search_query:
        dosen_all = dosen_all.filter(
            Q(nama__icontains=search_query) |
            Q(nidn__icontains=search_query) |
            Q(email__icontains=search_query)
        )
    
    # Filter by homebase
    homebase_filter = request.GET.get('homebase', '')
    if homebase_filter:
        dosen_all = dosen_all.filter(homebase_id=homebase_filter)
    
    # Get all jurusan for filter dropdown
    all_jurusan = Jurusan.objects.all()
    
    # Pagination
    paginator = Paginator(dosen_all, 10)  # 10 items per page
    page_number = request.GET.get('page')
    dosen = paginator.get_page(page_number)
    
    context = {
        'dosen': dosen,
        'all_jurusan': all_jurusan,
        'search_query': search_query,
        'homebase_filter': homebase_filter,
        'title': 'Daftar Dosen'
    }
    return render(request, 'mahasiswa/dosen_list.html', context)


@login_required
def dosen_detail(request, pk):
    """View untuk menampilkan detail dosen dan mata kuliah yang diampu"""
    dosen = get_object_or_404(Dosen, pk=pk)
    matakuliah_list = dosen.matakuliah_list.all()
    
    context = {
        'dosen': dosen,
        'matakuliah_list': matakuliah_list,
        'title': f'Detail - {dosen.nama}'
    }
    return render(request, 'mahasiswa/dosen_detail.html', context)


@login_required
def dosen_create(request):
    """View untuk menambah dosen baru"""
    if request.method == 'POST':
        form = DosenForm(request.POST)
        if form.is_valid():
            dosen = form.save()
            messages.success(request, f'Dosen {dosen.nama} berhasil ditambahkan!')
            return redirect('dosen_detail', pk=dosen.pk)
    else:
        form = DosenForm()
    
    context = {
        'form': form,
        'title': 'Tambah Dosen',
        'action': 'Tambah'
    }
    return render(request, 'mahasiswa/dosen_form.html', context)


@login_required
def dosen_update(request, pk):
    """View untuk edit dosen"""
    dosen = get_object_or_404(Dosen, pk=pk)
    
    if request.method == 'POST':
        form = DosenForm(request.POST, instance=dosen)
        if form.is_valid():
            form.save()
            messages.success(request, f'Data {dosen.nama} berhasil diupdate!')
            return redirect('dosen_detail', pk=dosen.pk)
    else:
        form = DosenForm(instance=dosen)
    
    context = {
        'form': form,
        'title': f'Edit - {dosen.nama}',
        'action': 'Update',
        'dosen': dosen
    }
    return render(request, 'mahasiswa/dosen_form.html', context)


@login_required
def dosen_delete(request, pk):
    """View untuk menghapus dosen"""
    dosen = get_object_or_404(Dosen, pk=pk)
    
    if request.method == 'POST':
        nama = dosen.nama
        dosen.delete()
        messages.success(request, f'Dosen {nama} berhasil dihapus!')
        return redirect('dosen_list')
    
    context = {
        'dosen': dosen,
        'title': f'Hapus - {dosen.nama}'
    }
    return render(request, 'mahasiswa/dosen_confirm_delete.html', context)


# ==================== MATAKULIAH VIEWS ====================

@login_required
def matakuliah_list(request):
    """View untuk menampilkan list semua mata kuliah dengan pagination dan search"""
    matakuliah_all = MataKuliah.objects.select_related('dosen_mk').all()
    
    # Search
    search_query = request.GET.get('search', '')
    if search_query:
        matakuliah_all = matakuliah_all.filter(
            Q(nama_mk__icontains=search_query) |
            Q(kode_mk__icontains=search_query)
        )
    
    # Filter by semester
    semester_filter = request.GET.get('semester', '')
    if semester_filter:
        matakuliah_all = matakuliah_all.filter(semester=semester_filter)
    
    # Pagination
    paginator = Paginator(matakuliah_all, 10)  # 10 items per page
    page_number = request.GET.get('page')
    matakuliah = paginator.get_page(page_number)
    
    # Semester choices for filter
    semester_choices = MataKuliah.SEMESTER_CHOICES
    
    context = {
        'matakuliah': matakuliah,
        'semester_choices': semester_choices,
        'search_query': search_query,
        'semester_filter': semester_filter,
        'title': 'Daftar Mata Kuliah'
    }
    return render(request, 'mahasiswa/matakuliah_list.html', context)


@login_required
def matakuliah_detail(request, pk):
    """View untuk menampilkan detail mata kuliah dan mahasiswa yang mengambil"""
    matakuliah = get_object_or_404(MataKuliah, pk=pk)
    mahasiswa_list = matakuliah.mhs_mk.all()
    
    context = {
        'matakuliah': matakuliah,
        'mahasiswa_list': mahasiswa_list,
        'title': f'Detail - {matakuliah.nama_mk}'
    }
    return render(request, 'mahasiswa/matakuliah_detail.html', context)


@login_required
def matakuliah_create(request):
    """View untuk menambah mata kuliah baru"""
    if request.method == 'POST':
        form = MataKuliahForm(request.POST)
        if form.is_valid():
            matakuliah = form.save()
            messages.success(request, f'Mata Kuliah {matakuliah.nama_mk} berhasil ditambahkan!')
            return redirect('matakuliah_detail', pk=matakuliah.pk)
    else:
        form = MataKuliahForm()
    
    context = {
        'form': form,
        'title': 'Tambah Mata Kuliah',
        'action': 'Tambah'
    }
    return render(request, 'mahasiswa/matakuliah_form.html', context)


@login_required
def matakuliah_update(request, pk):
    """View untuk edit mata kuliah"""
    matakuliah = get_object_or_404(MataKuliah, pk=pk)
    
    if request.method == 'POST':
        form = MataKuliahForm(request.POST, instance=matakuliah)
        if form.is_valid():
            form.save()
            messages.success(request, f'Data {matakuliah.nama_mk} berhasil diupdate!')
            return redirect('matakuliah_detail', pk=matakuliah.pk)
    else:
        form = MataKuliahForm(instance=matakuliah)
    
    context = {
        'form': form,
        'title': f'Edit - {matakuliah.nama_mk}',
        'action': 'Update',
        'matakuliah': matakuliah
    }
    return render(request, 'mahasiswa/matakuliah_form.html', context)


@login_required
def matakuliah_delete(request, pk):
    """View untuk menghapus mata kuliah"""
    matakuliah = get_object_or_404(MataKuliah, pk=pk)
    
    if request.method == 'POST':
        nama = matakuliah.nama_mk
        matakuliah.delete()
        messages.success(request, f'Mata Kuliah {nama} berhasil dihapus!')
        return redirect('matakuliah_list')
    
    context = {
        'matakuliah': matakuliah,
        'title': f'Hapus - {matakuliah.nama_mk}'
    }
    return render(request, 'mahasiswa/matakuliah_confirm_delete.html', context)
