from django import template
from django.urls import reverse

register = template.Library()


@register.inclusion_tag('mahasiswa/breadcrumb.html', takes_context=True)
def breadcrumb(context):
    """
    Template tag untuk menampilkan breadcrumb navigation
    Usage: {% load mahasiswa_tags %} then {% breadcrumb %}
    """
    request = context.get('request')
    breadcrumbs = []
    
    # Home
    breadcrumbs.append({
        'url': reverse('index'),
        'title': 'Beranda',
        'icon': 'house-door-fill'
    })
    
    # Current page based on URL name
    url_name = request.resolver_match.url_name if request and request.resolver_match else None
    
    if url_name:
        if 'mahasiswa' in url_name:
            # Add Mahasiswa list
            if url_name != 'mahasiswa_list':
                breadcrumbs.append({
                    'url': reverse('mahasiswa_list'),
                    'title': 'Daftar Mahasiswa',
                    'icon': 'people-fill'
                })
            
            # Add specific page
            if url_name == 'mahasiswa_list':
                breadcrumbs.append({'title': 'Daftar Mahasiswa', 'icon': 'people-fill'})
            elif url_name == 'mahasiswa_create':
                breadcrumbs.append({'title': 'Tambah Mahasiswa', 'icon': 'plus-circle'})
            elif url_name == 'mahasiswa_detail':
                mahasiswa = context.get('mahasiswa')
                if mahasiswa:
                    breadcrumbs.append({'title': f'Detail - {mahasiswa.nama}', 'icon': 'eye-fill'})
            elif url_name == 'mahasiswa_update':
                mahasiswa = context.get('mahasiswa')
                if mahasiswa:
                    breadcrumbs.append({'title': f'Edit - {mahasiswa.nama}', 'icon': 'pencil-fill'})
            elif url_name == 'mahasiswa_delete':
                mahasiswa = context.get('mahasiswa')
                if mahasiswa:
                    breadcrumbs.append({'title': f'Hapus - {mahasiswa.nama}', 'icon': 'trash-fill'})
                    
        elif 'jurusan' in url_name:
            # Add Jurusan list
            if url_name != 'jurusan_list':
                breadcrumbs.append({
                    'url': reverse('jurusan_list'),
                    'title': 'Daftar Jurusan',
                    'icon': 'building'
                })
            
            # Add specific page
            if url_name == 'jurusan_list':
                breadcrumbs.append({'title': 'Daftar Jurusan', 'icon': 'building'})
            elif url_name == 'jurusan_create':
                breadcrumbs.append({'title': 'Tambah Jurusan', 'icon': 'plus-circle'})
            elif url_name == 'jurusan_detail':
                jurusan = context.get('jurusan')
                if jurusan:
                    breadcrumbs.append({'title': f'Detail - {jurusan.nama}', 'icon': 'eye-fill'})
            elif url_name == 'jurusan_update':
                jurusan = context.get('jurusan')
                if jurusan:
                    breadcrumbs.append({'title': f'Edit - {jurusan.nama}', 'icon': 'pencil-fill'})
            elif url_name == 'jurusan_delete':
                jurusan = context.get('jurusan')
                if jurusan:
                    breadcrumbs.append({'title': f'Hapus - {jurusan.nama}', 'icon': 'trash-fill'})
    
    return {'breadcrumbs': breadcrumbs}
