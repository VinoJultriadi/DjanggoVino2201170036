from django.core.management.base import BaseCommand
from mahasiswa.models import Jurusan


class Command(BaseCommand):
    help = 'Mengisi data jurusan dengan informasi kontak dan alamat'

    def handle(self, *args, **kwargs):
        # Data jurusan yang akan diisi
        jurusan_data = [
            {
                'nama': 'Teknik Informatika',
                'kontak': '0751-856234',
                'alamat': 'Gedung Fakultas Teknik Lantai 3, Kampus UNP Air Tawar, Padang'
            },
            {
                'nama': 'Teknik Komputer',
                'kontak': '0751-856235',
                'alamat': 'Gedung Fakultas Teknik Lantai 2, Kampus UNP Air Tawar, Padang'
            },
            {
                'nama': 'Sistem Informasi',
                'kontak': '0751-856236',
                'alamat': 'Gedung Fakultas Teknik Lantai 4, Kampus UNP Air Tawar, Padang'
            },
            {
                'nama': 'Manajemen Informatika',
                'kontak': '0751-856237',
                'alamat': 'Gedung Fakultas Teknik Lantai 1, Kampus UNP Air Tawar, Padang'
            }
        ]

        # Hapus data lama jika ada
        deleted_count = Jurusan.objects.all().count()
        Jurusan.objects.all().delete()
        if deleted_count > 0:
            self.stdout.write(self.style.WARNING(f'Menghapus {deleted_count} data jurusan lama'))

        # Tambahkan data baru
        created_count = 0
        for data in jurusan_data:
            jurusan, created = Jurusan.objects.get_or_create(
                nama=data['nama'],
                defaults={
                    'kontak': data['kontak'],
                    'alamat': data['alamat']
                }
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Berhasil menambahkan: {jurusan.nama}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'- {jurusan.nama} sudah ada')
                )

        self.stdout.write(
            self.style.SUCCESS(f'\n=== Selesai! Total {created_count} jurusan berhasil ditambahkan ===')
        )
