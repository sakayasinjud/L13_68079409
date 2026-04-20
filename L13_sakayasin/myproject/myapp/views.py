from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Student
from .forms import StudentForm


# 🔍 แสดงข้อมูล + ค้นหา
def index(request):
    students = Student.objects.all()

    query = request.GET.get('q')  # รับค่าจาก input name="q"

    if query:
        students = students.filter(
            Q(name__icontains=query) | Q(age__icontains=query)
        )

    return render(request, 'index.html', {'students': students})


# ➕ เพิ่มข้อมูล
def create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = StudentForm()

    return render(request, 'form.html', {'form': form})


# ✏️ แก้ไขข้อมูล
def update(request, id):
    student = get_object_or_404(Student, pk=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = StudentForm(instance=student)

    return render(request, 'form.html', {'form': form})


# ❌ ลบข้อมูล
def delete(request, id):
    student = get_object_or_404(Student, pk=id)
    student.delete()
    return redirect('index')