from django.core.management.base import BaseCommand
from portfolio.models import Skill, Experience, Project, Testimonial, Certification


class Command(BaseCommand):
    help = 'Seeds the database with portfolio data from CV'

    def handle(self, *args, **options):
        self.stdout.write('Seeding database...')

        self._seed_skills()
        self._seed_experiences()
        self._seed_projects()
        self._seed_testimonials()
        self._seed_certifications()

        self.stdout.write(self.style.SUCCESS('Database seeded successfully!'))

    def _seed_skills(self):
        Skill.objects.all().delete()
        skills = [
            # Languages & Frameworks
            {'name': 'Python', 'category': 'language', 'proficiency': 95, 'icon_class': 'devicon-python-plain', 'order': 1},
            {'name': 'Django', 'category': 'language', 'proficiency': 92, 'icon_class': 'devicon-django-plain', 'order': 2},
            {'name': 'JavaScript', 'category': 'language', 'proficiency': 80, 'icon_class': 'devicon-javascript-plain', 'order': 3},
            {'name': 'Java', 'category': 'language', 'proficiency': 70, 'icon_class': 'devicon-java-plain', 'order': 4},
            {'name': 'C#', 'category': 'language', 'proficiency': 65, 'icon_class': 'devicon-csharp-plain', 'order': 5},
            {'name': 'AJAX', 'category': 'language', 'proficiency': 78, 'icon_class': '', 'order': 6},
            {'name': 'VB.NET', 'category': 'language', 'proficiency': 60, 'icon_class': '', 'order': 7},
            # Databases
            {'name': 'MySQL', 'category': 'database', 'proficiency': 88, 'icon_class': 'devicon-mysql-plain', 'order': 1},
            {'name': 'PostgreSQL', 'category': 'database', 'proficiency': 85, 'icon_class': 'devicon-postgresql-plain', 'order': 2},
            {'name': 'SQLite', 'category': 'database', 'proficiency': 90, 'icon_class': 'devicon-sqlite-plain', 'order': 3},
            # Tools & Platforms
            {'name': 'Git', 'category': 'tool', 'proficiency': 85, 'icon_class': 'devicon-git-plain', 'order': 1},
            {'name': 'AWS', 'category': 'tool', 'proficiency': 60, 'icon_class': 'devicon-amazonwebservices-original', 'order': 2},
            {'name': 'Heroku', 'category': 'tool', 'proficiency': 75, 'icon_class': 'devicon-heroku-original', 'order': 3},
            {'name': 'Postman', 'category': 'tool', 'proficiency': 80, 'icon_class': '', 'order': 4},
            {'name': 'VS Code', 'category': 'tool', 'proficiency': 95, 'icon_class': 'devicon-vscode-plain', 'order': 5},
            {'name': 'VMware', 'category': 'tool', 'proficiency': 70, 'icon_class': '', 'order': 6},
            # Creative & AI Tools
            {'name': 'ChatGPT / AI Assistants', 'category': 'creative', 'proficiency': 90, 'icon_class': '', 'order': 1},
            {'name': 'GitHub Copilot', 'category': 'creative', 'proficiency': 88, 'icon_class': '', 'order': 2},
            {'name': 'Photoshop', 'category': 'creative', 'proficiency': 75, 'icon_class': 'devicon-photoshop-plain', 'order': 3},
            {'name': 'OBS Studio', 'category': 'creative', 'proficiency': 85, 'icon_class': '', 'order': 4},
            {'name': 'CapCut', 'category': 'creative', 'proficiency': 80, 'icon_class': '', 'order': 5},
            # Specialties
            {'name': 'Web Development', 'category': 'specialty', 'proficiency': 92, 'icon_class': '', 'order': 1},
            {'name': 'Desktop App Dev', 'category': 'specialty', 'proficiency': 70, 'icon_class': '', 'order': 2},
            {'name': 'Graphic Design', 'category': 'specialty', 'proficiency': 75, 'icon_class': '', 'order': 3},
            {'name': 'AI-Assisted Production', 'category': 'specialty', 'proficiency': 88, 'icon_class': '', 'order': 4},
            {'name': 'Live Production', 'category': 'specialty', 'proficiency': 80, 'icon_class': '', 'order': 5},
            {'name': 'Technical Support', 'category': 'specialty', 'proficiency': 90, 'icon_class': '', 'order': 6},
        ]
        for s in skills:
            Skill.objects.create(**s)
        self.stdout.write(f'  Created {len(skills)} skills')

    def _seed_experiences(self):
        Experience.objects.all().delete()
        experiences = [
            {
                'title': 'Project Development Officer II – ITO',
                'organization': 'DSWD Field Office Caraga',
                'location': 'Butuan City, Philippines',
                'start_year': 2024,
                'is_current': True,
                'description': 'Designed, developed, and maintained full-stack systems including CRES. Conducted network penetration tests and implemented cybersecurity measures. Created UI/UX designs using AI-enhanced creative tools.',
                'order': 1,
            },
            {
                'title': 'Project Development Officer I – ITO',
                'organization': 'DSWD Field Office Caraga',
                'location': 'Butuan City, Philippines',
                'start_year': 2024,
                'end_year': 2024,
                'description': 'Managed and secured databases, maintaining accuracy and integrity. Supported backend module development and user-interface design using AI-driven prototyping tools.',
                'order': 2,
            },
            {
                'title': 'Administrative Assistant (IT Support)',
                'organization': 'DSWD Field Office Caraga',
                'location': 'Butuan City, Philippines',
                'start_year': 2022,
                'end_year': 2023,
                'description': 'Developed a Library System using Django Python. Designed visual and communication materials. Coordinated live event productions and streaming operations.',
                'order': 3,
            },
            {
                'title': 'Support Officer (Freelancer)',
                'organization': 'Quipper Philippines',
                'location': 'Surigao, Philippines',
                'start_year': 2022,
                'end_year': 2022,
                'description': 'Provided technical support to schools and implemented online systems. Collaborated with administrators to adopt digital solutions.',
                'order': 4,
            },
            {
                'title': 'IT Staff / Programmer / IT Instructor',
                'organization': 'Saint Joseph Institute of Technology (SJIT)',
                'location': 'Butuan City, Philippines',
                'start_year': 2019,
                'end_year': 2022,
                'description': 'Taught ICT courses and supervised practical projects. Built and managed databases and web-based systems using Django Python. Directed live event productions.',
                'order': 5,
            },
        ]
        for e in experiences:
            Experience.objects.create(**e)
        self.stdout.write(f'  Created {len(experiences)} experiences')

    def _seed_projects(self):
        Project.objects.all().delete()
        projects = [
            {
                'title': 'SoctechKhub',
                'slug': 'soctechkhub',
                'category': 'web',
                'short_description': 'A modern social technology hub platform built with Django and Tailwind CSS, delivering a fast, responsive, and visually polished user experience.',
                'full_description': 'SoctechKhub is a full-featured social technology hub platform developed using Django on the backend and Tailwind CSS on the frontend. The system provides a clean, modern interface with responsive design across all devices. Key features include dynamic content management, user interaction capabilities, and a streamlined admin workflow. Tailwind CSS powers the utility-first styling for rapid UI development while Django handles robust data management, authentication, and server-side logic.',
                'technologies': 'Django, Python, Tailwind CSS, JavaScript, SQLite',
                'featured': True,
                'order': 1,
            },
            {
                'title': 'CRES System',
                'slug': 'cres-system',
                'category': 'web',
                'short_description': 'Client Relations and Engagement System – A secure, AI-supported complaint management platform used by DSWD Caraga.',
                'full_description': 'The CRES (Client Relations and Engagement System) is a comprehensive complaint management platform designed for the Department of Social Welfare and Development (DSWD) Caraga region. Built with Django Python, it features secure authentication via GlobalProtect, real-time complaint tracking, automated workflow management, and AI-assisted categorization of client concerns. The system serves multiple offices and handles sensitive citizen data with enterprise-grade security measures.',
                'technologies': 'Django, Python, PostgreSQL, JavaScript, AJAX, HTML/CSS, GlobalProtect',
                'live_url': 'https://caraga-cres-staging.dswd.gov.ph',
                'featured': True,
                'order': 2,
            },
            {
                'title': 'Library Management System',
                'slug': 'library-system',
                'category': 'system',
                'short_description': 'Django-based internal library management system with book tracking, borrower management, and reporting features.',
                'full_description': 'A fully-featured Library Management System built with Django Python for internal use at DSWD Caraga. Features include book cataloging, borrower registration and tracking, due date management with automated notifications, search and filter capabilities, and comprehensive reporting. Integrated with the local network for seamless access across departments.',
                'technologies': 'Django, Python, SQLite, HTML, CSS, JavaScript',
                'featured': True,
                'order': 3,
            },
            {
                'title': 'Tracking Records System',
                'slug': 'tracking-records',
                'category': 'system',
                'short_description': 'Custom Django system for academic record tracking with secure authentication and real-time data management.',
                'full_description': 'An academic record tracking system designed for Saint Joseph Institute of Technology. The system enables efficient tracking of student records, grades, and academic progress. Built with Django and MySQL, it features role-based access control, real-time data updates, export functionality, and comprehensive search capabilities.',
                'technologies': 'Django, Python, MySQL, Bootstrap, JavaScript',
                'featured': True,
                'order': 4,
            },
            {
                'title': 'Live Production & Streaming Setup',
                'slug': 'live-production',
                'category': 'design',
                'short_description': 'Designed and managed live event production setups including streaming, graphics, and technical coordination.',
                'full_description': 'Coordinated and managed live event productions for both DSWD Caraga and SJIT. This includes setting up OBS Studio streaming configurations, designing event graphics and overlays with AI-enhanced tools, managing multi-camera setups, and ensuring smooth technical operations during live events, conferences, and institutional ceremonies.',
                'technologies': 'OBS Studio, Photoshop, CapCut, AI Graphics Tools',
                'order': 4,
            },
            {
                'title': 'AI-Enhanced Workflow Automation',
                'slug': 'ai-workflow',
                'category': 'ai',
                'short_description': 'Integrated AI-powered tools to streamline code generation, testing, documentation, and design workflows.',
                'full_description': 'Leveraged AI-assisted development tools including GitHub Copilot, ChatGPT, and Midjourney to dramatically accelerate production workflows. This includes automated code generation and review, AI-enhanced UI/UX prototyping, intelligent documentation generation, and creative design automation for institutional materials.',
                'technologies': 'ChatGPT, GitHub Copilot, Midjourney, Python, Django',
                'order': 5,
            },
            {
                'title': 'Network Security Implementation',
                'slug': 'network-security',
                'category': 'ai',
                'short_description': 'Conducted penetration tests and implemented cybersecurity measures to protect government data systems.',
                'full_description': 'Led cybersecurity initiatives at DSWD Caraga, conducting comprehensive network penetration testing using industry-standard tools. Implemented security measures including firewall configuration, intrusion detection, secure authentication protocols, and data encryption. Established security policies and conducted staff training on cybersecurity best practices.',
                'technologies': 'Kali Linux, Wireshark, Nmap, GlobalProtect, VMware',
                'order': 6,
            },
        ]
        for p in projects:
            Project.objects.create(**p)
        self.stdout.write(f'  Created {len(projects)} projects')

    def _seed_testimonials(self):
        Testimonial.objects.all().delete()
        testimonials = [
            {
                'name': 'Regional Director',
                'role': 'Executive Leadership',
                'organization': 'DSWD Caraga',
                'content': 'Karl Kevin is an exceptional developer who consistently delivers high-quality systems. His work on CRES has been transformative for our operations, improving our complaint resolution efficiency significantly.',
                'rating': 5,
                'order': 1,
            },
            {
                'name': 'Department Head',
                'role': 'IT Department',
                'organization': 'Saint Joseph Institute of Technology',
                'content': 'His ability to combine AI innovation with traditional development makes him a valuable asset to any team. He taught with passion and always went above and beyond for his students and the institution.',
                'rating': 5,
                'order': 2,
            },
            {
                'name': 'School Administrator',
                'role': 'Education Partner',
                'organization': 'Quipper Philippines Partner School',
                'content': 'Kevin helped us implement our online learning systems smoothly. His technical support and patience with our staff made the digital transition seamless. A true professional.',
                'rating': 5,
                'order': 3,
            },
        ]
        for t in testimonials:
            Testimonial.objects.create(**t)
        self.stdout.write(f'  Created {len(testimonials)} testimonials')

    def _seed_certifications(self):
        Certification.objects.all().delete()
        certifications = [
            {'title': 'Cyber Security Training', 'issuer': 'Udemy', 'year': 2024, 'order': 1},
            {'title': 'Learn Python & Ethical Hacking from Scratch', 'issuer': 'Udemy', 'year': 2024, 'order': 2},
            {'title': 'Django Python from Scratch', 'issuer': 'Udemy', 'year': 2024, 'order': 3},
            {'title': 'Network Security', 'issuer': 'Udemy', 'year': 2024, 'order': 4},
            {'title': 'Introduction to CSS', 'issuer': 'TESDA', 'year': 2022, 'order': 5},
            {'title': 'Setting Up Computer Networks & Servers', 'issuer': 'TESDA', 'year': 2022, 'order': 6},
            {'title': 'Installing & Configuring Computer Systems', 'issuer': 'TESDA', 'year': 2022, 'order': 7},
        ]
        for c in certifications:
            Certification.objects.create(**c)
        self.stdout.write(f'  Created {len(certifications)} certifications')
