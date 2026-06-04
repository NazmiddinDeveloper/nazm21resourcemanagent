import requests
from django.shortcuts import render, redirect, get_object_or_404
from .models import Shift, Task
from .forms import TaskForm

def home(request):
    # 1. Yangi vazifa (Task) qo'shish qismi (POST so'rov kelganda)
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')  # Vazifa saqlangach, sahifani yangilash
    else:
        form = TaskForm()  # Sahifaga shunchaki kirganda bo'sh forma berish

    # 2. Vazifalar ro'yxati va Progress hisoblash
    tasks = Task.objects.all().order_by('-created_at')  # Hamma vazifalar (yandilari tepada)
    total_tasks = tasks.count()
    completed_tasks = tasks.filter(is_completed=True).count()
    progress_percentage = int((completed_tasks / total_tasks) * 100) if total_tasks > 0 else 0

    # 3. Smenalar qismi (Yaqindagi 3 ta smena)
    upcoming_shifts = Shift.objects.order_by('date')[:3]

    # 4. Namoz vaqtlari API qismi
    prayer_times = None
    try:
        url = "https://namoz-vaqti.uz/index.php?format=json&region=toshkent-shahri&period=today"
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            data = response.json()
            times = data['today']['times']
            prayer_times = {
                'tong_saharlik': times.get('bomdod'),
                'quyosh': times.get('quyosh'),
                'peshin': times.get('peshin'),
                'asr': times.get('asr'),
                'shom_iftor': times.get('shom'),
                'xufton': times.get('xufton'),
            }
    except Exception as e:
        print("API Xatosi:", e)

    # 5. Barcha ma'lumotlarni HTML sahifaga uzatish (Context)
    context = {
        'tasks': tasks,
        'form': form,
        'progress_percentage': progress_percentage,
        'completed_tasks': completed_tasks,
        'total_tasks': total_tasks,
        'upcoming_shifts': upcoming_shifts,
        'prayer_times': prayer_times,
    }
    return render(request, 'dashboard/home.html', context)

def toggle_task(request, task_id):
    # Vazifa holatini o'zgartirish (Bajarilgan -> Bajarilmagan yoki aksincha)
    task = get_object_or_404(Task, id=task_id)
    task.is_completed = not task.is_completed
    task.save()
    return redirect('home')
