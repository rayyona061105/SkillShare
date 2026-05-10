from django.shortcuts import render, redirect, get_object_or_404
from .forms import ProjectForm, SignUpForm, UserUpdateForm
from django.contrib.auth.decorators import login_required
from .models import Project, Comment, User, Activity
from django.http import HttpResponse
from django.contrib.auth import login
from django.contrib import messages

@login_required
def project_list(request):
    projects = Project.objects.all().order_by('created_at')#сверху добавляется новые проекты
    return render(request, 'projects/index.html', {'projects': projects})

@login_required
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    return render(request, 'projects/detail.html', {'project': project})

def index(request):
    activities = Activity.objects.select_related('user', 'project').all().order_by('-created')[:10] 
    return render(request, 'projects/index.html', {'activities': activities})

@login_required
def profile(request):
    #собственные проекты
    user_projects = Project.objects.filter(author=request.user)
    
    # Проекты других студентов, которые сохранили
    saved_projects = request.user.saved_projects.all()

    context = {
        'user': request.user,
        'projects': user_projects,
        'saved_projects': saved_projects, 
    }
    return render(request, 'projects/profile.html', context)

@login_required
def upload_project(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            project = form.save(commit=False)
            project.author = request.user #приззываем проект к текущему студенту
            project.save()
            Activity.objects.create(user=request.user, project=project)
            messages.success(request, "Поздравляем! Ваш проект успешно опубликован")
            return redirect('profile')# после загрузки возвращаем в личный кабинет
    else:
        form = ProjectForm()
    return render(request, 'projects/upload.html', {'form': form})

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)#сразу логиним пользователя после регистрации
            return redirect('profile')
        
    else:
        form = SignUpForm()
    return render(request, 'projects/signup.html', {'form': form})

@login_required#осхранять могут только авторизованные
def toggle_save_project(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.user in project.saved_by.all():
        project.saved_by.remove(request.user)#убираем из сохранных
    else:
        project.saved_by.add(request.user)#добавляем
    next_page = request.META.get('HTTP_REFERER')
    if next_page:
        return redirect(next_page)
    return redirect('project_detail', pk=pk)



@login_required
def edit_profile(request):
    if request.method == 'POST':
        form = UserUpdateForm(request.POST, request.FILES, instance=request.user) # Используем твою форму
        if form.is_valid():
            form.save()
            messages.success(request, 'Ваш профиль успешно обновлен')
            return redirect('profile') # Возвращаем в кабинет
    else:
        form = UserUpdateForm(instance=request.user) # Старые данные подтянутся сюда

    return render(request, 'projects/edit_profile.html', {
        'form': form # Передаем как 'form'
    })

def add_comment(request, project_pk):
    if request.method == "POST" and request.user.is_authenticated:
        project = get_object_or_404(Project, pk=project_pk)
        text = request.POST.get('text')
        if text:
            Comment.objects.create(
                project=project,
                author=request.user,
                text=text
            )
    return redirect('project_detail', pk=project_pk)

@login_required
def user_list(request):
    users = User.objects.all().exclude(is_superuser=True)#получаем всех кроме админов
    return render(request, 'projects/user_list.html', {'users': users})

def public_profile(request, username):
    person = User.objects.get(username=username) #получаем все проекты которые загрузил этот пользователь
    projects = Project.objects.filter(author=person)

    return render(request, 'projects/public_profile.html',{
        'person': person,
        'projects': projects
    })

@login_required
def my_projects(request):
    #
    projects = Project.objects.filter(author=request.user).order_by('-id')
    return render(request, 'projects/my_projects.html', {'projects':projects})