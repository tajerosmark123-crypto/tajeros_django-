from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm

# Listahan ng mga Estudyante
def student_list(request):
    students = Student.objects.all()
    return render(request, 'enrollment/student_list.html', {'students': students})

# Pang-Add at Pang-Edit
def student_edit(request, pk=None):
    if pk:
        student = get_object_or_404(Student, pk=pk)
    else:
        student = Student()

    form = StudentForm(request.POST or None, instance=student)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('student_list')
    return render(request, 'enrollment/student_form.html', {'form': form})

# Pang-Delete
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'enrollment/student_confirm_delete.html', {'student': student})