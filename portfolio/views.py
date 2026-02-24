import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Skill, Experience, Project, Testimonial, Certification
from .forms import ContactForm


def index(request):
    context = {
        'skills': Skill.objects.all(),
        'skill_categories': Skill.CATEGORY_CHOICES,
        'experiences': Experience.objects.all(),
        'projects': Project.objects.all(),
        'featured_projects': Project.objects.filter(featured=True),
        'project_categories': Project.CATEGORY_CHOICES,
        'testimonials': Testimonial.objects.all(),
        'certifications': Certification.objects.all(),
        'contact_form': ContactForm(),
    }
    return render(request, 'portfolio/index.html', context)


@require_POST
def contact_submit(request):
    try:
        data = json.loads(request.body)
        form = ContactForm(data)
        if form.is_valid():
            form.save()
            return JsonResponse({
                'status': 'success',
                'message': 'Thank you! Your message has been sent successfully.'
            })
        return JsonResponse({
            'status': 'error',
            'errors': form.errors
        }, status=400)
    except json.JSONDecodeError:
        return JsonResponse({
            'status': 'error',
            'message': 'Invalid request data.'
        }, status=400)


def project_detail_api(request, slug):
    try:
        project = Project.objects.get(slug=slug)
        return JsonResponse({
            'title': project.title,
            'category': project.get_category_display(),
            'short_description': project.short_description,
            'full_description': project.full_description,
            'technologies': project.tech_list,
            'image': project.image.url if project.image else '',
            'live_url': project.live_url,
            'github_url': project.github_url,
        })
    except Project.DoesNotExist:
        return JsonResponse({'error': 'Project not found'}, status=404)
