from django.db import models


class Skill(models.Model):
    CATEGORY_CHOICES = [
        ('language', 'Languages & Frameworks'),
        ('database', 'Databases'),
        ('tool', 'Tools & Platforms'),
        ('creative', 'Creative & AI Tools'),
        ('specialty', 'Specialties'),
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    proficiency = models.IntegerField(default=80, help_text="Proficiency percentage (0-100)")
    icon_class = models.CharField(max_length=100, blank=True, help_text="Font Awesome or Devicon class")
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class Experience(models.Model):
    title = models.CharField(max_length=200)
    organization = models.CharField(max_length=200)
    location = models.CharField(max_length=200, blank=True)
    start_year = models.IntegerField()
    end_year = models.IntegerField(null=True, blank=True)
    is_current = models.BooleanField(default=False)
    description = models.TextField()
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', '-start_year']

    def __str__(self):
        return f"{self.title} @ {self.organization}"

    @property
    def year_range(self):
        if self.is_current:
            return f"{self.start_year} – Present"
        if self.end_year and self.end_year != self.start_year:
            return f"{self.start_year} – {self.end_year}"
        return str(self.start_year)


class Project(models.Model):
    CATEGORY_CHOICES = [
        ('web', 'Web Development'),
        ('system', 'Systems'),
        ('design', 'Design'),
        ('ai', 'AI / Automation'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    short_description = models.CharField(max_length=300)
    full_description = models.TextField()
    technologies = models.CharField(max_length=500, help_text="Comma-separated list")
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    live_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title

    @property
    def tech_list(self):
        return [t.strip() for t in self.technologies.split(',')]


class Testimonial(models.Model):
    name = models.CharField(max_length=200)
    role = models.CharField(max_length=200)
    organization = models.CharField(max_length=200, blank=True)
    content = models.TextField()
    avatar = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    rating = models.IntegerField(default=5)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.name} - {self.role}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    subject = models.CharField(max_length=300)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"


class Certification(models.Model):
    title = models.CharField(max_length=300)
    issuer = models.CharField(max_length=200)
    year = models.IntegerField()
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', '-year']

    def __str__(self):
        return self.title
