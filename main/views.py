from django.shortcuts import render

# Membuat view yang akan menyajikan template HTML kita.
def gpa_calculator_view(request):
    """
    Menyajikan halaman HTML GPA Calculator.
    Karena semua logika (HTML, CSS, JS, Firebase) berada di dalam file HTML tunggal,
    view ini hanya bertugas memuat template tersebut.
    """
    return render(request, 'index.html')