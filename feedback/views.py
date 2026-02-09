from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Course, Feedback

# Create your views here.
def home(request):
    courses = Course.objects.all()
    recent_feedbacks = Feedback.objects.all()[:6]
    context = {
        'courses': courses,
        'recent_feedbacks': recent_feedbacks
    }
    return render(request, 'feedback/home.html', context)

def course_list(request):
    courses = Course.objects.all()
    return render(request, 'feedback/course_list.html', {'courses': courses})

def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    feedbacks = course.feedbacks.all()
    avg_rating = 0
    if feedbacks:
        avg_rating = sum([f.rating for f in feedbacks]) / len(feedbacks)
    
    context = {
        'course': course,
        'feedbacks': feedbacks,
        'avg_rating': round(avg_rating, 1)
    }
    return render(request, 'feedback/course_detail.html', context)

def feedback_create(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    
    if request.method == 'POST':
        student_name = request.POST.get('student_name')
        email = request.POST.get('email')
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')
        
        if student_name and email and rating and comment:
            Feedback.objects.create(
                course=course,
                student_name=student_name,
                email=email,
                rating=int(rating),
                comment=comment
            )
            messages.success(request, 'Feedback submitted successfully!')
            return redirect('course_detail', course_id=course.id)
        else:
            messages.error(request, 'Please fill all fields.')
    
    return render(request, 'feedback/feedback_form.html', {'course': course})

def feedback_edit(request, feedback_id):
    feedback = get_object_or_404(Feedback, id=feedback_id)
    
    if request.method == 'POST':
        feedback.student_name = request.POST.get('student_name')
        feedback.email = request.POST.get('email')
        feedback.rating = int(request.POST.get('rating'))
        feedback.comment = request.POST.get('comment')
        feedback.save()
        messages.success(request, 'Feedback updated successfully!')
        return redirect('course_detail', course_id=feedback.course.id)
    
    return render(request, 'feedback/feedback_edit.html', {'feedback': feedback})

def feedback_delete(request, feedback_id):
    feedback = get_object_or_404(Feedback, id=feedback_id)
    course_id = feedback.course.id
    
    if request.method == 'POST':
        feedback.delete()
        messages.success(request, 'Feedback deleted successfully!')
        return redirect('course_detail', course_id=course_id)
    
    return render(request, 'feedback/feedback_confirm_delete.html', {'feedback': feedback})