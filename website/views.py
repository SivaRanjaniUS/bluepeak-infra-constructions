from django.shortcuts import render, redirect
from django.http import Http404
from django.contrib import messages
from django.urls import reverse

from .forms import ConsultationForm, ContactForm


SERVICES = [
    {
        'id': 'residential',
        'title': 'Residential Construction',
        'image': 'c1.png',
        'description': 'Custom-built homes with quality materials and timely delivery.',
    },
    {
        'id': 'commercial',
        'title': 'Commercial Construction',
        'image': 'c2.png',
        'description': 'Modern and durable spaces designed for business growth.',
    },
    {
        'id': 'maintenance',
        'title': 'Maintenance Services',
        'image': 'c3.png',
        'description': 'Complete repair and upkeep solutions for your property.',
    },
    {
        'id': 'interior',
        'title': 'Interior Planning & Designing',
        'image': 'c4.png',
        'description': 'Smart, stylish interiors tailored to your lifestyle.',
    },
    {
        'id': 'renovation',
        'title': 'Renovation & Remodeling',
        'image': 'c5.png',
        'description': 'Upgrade old spaces into modern, functional designs.',
    },
    {
        'id': 'architectural',
        'title': 'Architectural Plans',
        'image': 'c6.png',
        'description': 'Accurate blueprints and approval-ready designs.',
    },
]


FEATURES = [
    {
        'icon': 'bi-shield-check',
        'title': 'Guaranteed Price Protection',
        'description': 'No hidden costs. No surprises. Transparent and detailed quotations before project start.',
    },
    {
        'icon': 'bi-check2-circle',
        'title': '440+ Quality Checks',
        'description': 'Every stage of construction undergoes strict quality inspection.',
    },
    {
        'icon': 'bi-clock',
        'title': 'Timely Delivery',
        'description': 'We follow structured planning and milestone tracking to ensure on-time completion.',
    },
    {
        'icon': 'bi-credit-card',
        'title': 'Payment in Stages',
        'description': 'Pay in flexible construction-linked stages for financial convenience.',
    },
    {
        'icon': 'bi-broadcast',
        'title': '24/7 Real-Time Tracking',
        'description': 'Monitor your project progress digitally from anywhere.',
    },
]


PROCESS_STEPS = [
    {
        'title': 'Technical Consultation',
        'image': 'ChatGPT Image Mar 2, 2026, 02_19_55 PM.png',
        'description': (
            'Share your vision for your dream home with our experienced '
            'architects. Leveraging advanced technology and extensive '
            'design & construction expertise, we provide tailored solutions '
            'that meet your specific requirements and budget, transforming '
            'your vision into a reality.'
        ),
    },
    {
        'title': 'Booking',
        'image': 'ChatGPT Image Mar 2, 2026, 02_21_10 PM.png',
        'description': (
            'Confirm your project requirements, review the quotation '
            'and complete the booking process. Our team will guide you '
            'through the agreement and project schedule.'
        ),
    },
    {
        'title': 'Design and Planning',
        'image': 'design-planning.png',
        'description': (
            'Collaborate with our highly skilled architects to design your '
            'home that reflects your personal style and functional needs. '
            'Our design process incorporates the latest technology to develop '
            'precise architectural plans, which are then handed over to our '
            'experienced Civil Engineers for Structural and MEP Drawings. '
            'Upon approval of these plans, Our AI seamlessly schedules the '
            'project and transitions it to the construction phase.'
        ),
    },
    {
        'title': 'Home Construction',
        'image': 'ChatGPT Image Mar 2, 2026, 02_23_26 PM.png',
        'description': (
            'Experience the construction of your dream home with our skilled '
            'team, utilizing state-of-the-art technology to ensure the highest '
            'standards of quality and safety. Benefit from continuous '
            'inspections with over 440+ quality checks, and stay informed '
            'with regular updates through your real-time construction project '
            'dashboard.'
        ),
    },
    {
        'title': 'Move-in',
        'image': 'ChatGPT Image Mar 2, 2026, 02_25_23 PM.png',
        'description': (
            'Move into your new home with a 10-year structural warranty. '
            'Our commitment to quality and customer satisfaction continues '
            'even after project completion. Post-construction, our experienced '
            'team is available for any service and maintenance needs. '
            'Additionally, you can opt for our advanced maintenance package '
            'to ensure long-term durability and peace of mind.'
        ),
    },
]


TESTIMONIALS = [
    {
        'name': 'Arjun Mehta',
        'project': 'Commercial Office Space – Hyderabad',
        'image': 'professional-linkedin-profile-photo-young-man-suit-tie-smiling-confidently_1141323-1517.avif',
        'review': (
            'Their team handled everything from design to approvals. '
            'Professional engineers and smooth execution made the '
            'entire process stress-free.'
        ),
    },
    {
        'name': 'Karthik Iyer',
        'project': 'Residential Construction – Chennai',
        'image': 'head-shot-portrait-happy-indian-600nw-2619939871.webp',
        'review': (
            'The real-time tracking feature was very helpful. '
            'We could monitor progress anytime. Highly recommended '
            'construction partner.'
        ),
    },
    {
        'name': 'Priya Sharma',
        'project': 'Interior Designing – Bangalore',
        'image': 'p2.png',
        'review': (
            'The team understood our requirements perfectly. '
            'Their attention to detail and commitment to quality '
            'made our dream home a reality.'
        ),
    },
    {
        'name': 'David Miller',
        'project': 'Commercial Construction – Coimbatore',
        'image': 'p3.png',
        'review': (
            'Excellent project management and transparent communication. '
            'The project was completed on time with outstanding '
            'quality and professionalism.'
        ),
    },
]


BANK_PARTNERS = [
    {'name': 'Godrej Housing Finance', 'image': 'godrej.webp'},
    {'name': 'HDFC Home Loans', 'image': 'hdfc_home_loan.webp'},
    {'name': 'Housing.com', 'image': 'housing.webp'},
    {'name': 'SBI Home Loans', 'image': 'sbi_home_loan.webp'},
    {'name': 'Bajaj Finserv', 'image': 'bajaj.webp'},
    {'name': 'Basic', 'image': 'basic.webp'},
]

PROJECT_CATEGORIES = [
    {'id': 'all', 'label': 'All'},
    {'id': 'residential', 'label': 'Residential'},
    {'id': 'commercial', 'label': 'Commercial'},
    {'id': 'interior', 'label': 'Interior'},
    {'id': 'renovation', 'label': 'Renovation'},
]


PROJECTS = [
    {
        'slug': 'lakeview-villa',
        'title': 'Lakeview Villa – Chennai',
        'category': 'residential',
        'location': 'Chennai',
        'area': '3,200 Sq.ft',
        'image': 'pr1.png',
        'type': '',
        'status': '',
        'description': '',
    },
    {
        'slug': 'metro-business-hub',
        'title': 'Metro Business Hub – Bangalore',
        'category': 'commercial',
        'location': 'Bangalore',
        'area': '12,000 Sq.ft',
        'image': 'pr2.png',
        'type': 'Commercial Office Space',
        'status': 'Completed',
        'description': (
            'A multi-floor commercial office building '
            'with modern glass façade and efficient '
            'workspace planning.'
        ),
    },
    {
        'slug': 'green-meadows-residence',
        'title': 'Green Meadows Residence',
        'category': 'residential',
        'location': 'Coimbatore',
        'area': '2,400 Sq.ft',
        'image': 'pr3.png',
        'type': 'Independent Home',
        'status': 'Completed',
        'description': (
            'A contemporary independent home built '
            'with vastu-compliant design and premium '
            'materials.'
        ),
    },
    {
        'slug': 'skyline-retail-plaza',
        'title': 'Skyline Retail Plaza',
        'category': 'commercial',
        'location': 'Hyderabad',
        'area': '8,500 Sq.ft',
        'image': 'pr4.png',
        'type': '',
        'status': '',
        'description': '',
    },
    {
        'slug': 'heritage-home-renovation',
        'title': 'Heritage Home Renovation',
        'category': 'renovation',
        'location': 'Chennai',
        'area': '1,800 Sq.ft',
        'image': 'pr5.png',
        'type': 'Renovation Project',
        'status': 'Completed',
        'description': (
            'Complete structural upgrade and interior '
            'transformation of a 15-year-old house '
            'into a modern living space.'
        ),
    },
    {
        'slug': 'palm-grove-apartments',
        'title': 'Palm Grove Apartments',
        'category': 'residential',
        'location': 'Trichy',
        'area': '15,000 Sq.ft',
        'image': 'pr6.png',
        'type': '',
        'status': '',
        'description': '',
    },
]


def home(request):

    if request.method == 'POST':

        form = ConsultationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Thank you! Our expert will contact you shortly.'
            )

            return redirect(
                reverse('website:home') + '#consultation'
            )

    else:
        form = ConsultationForm(
            initial={'location': 'Chennai'}
        )

    context = {
        'form': form,
        'services': SERVICES,
        'features': FEATURES,
        'process_steps': PROCESS_STEPS,
        'testimonials': TESTIMONIALS,
        'bank_partners': BANK_PARTNERS,
    }

    return render(request, 'website/home.html', context)


def services(request):
    return render(request, 'website/services.html')


def projects(request):

    context = {
        'projects': PROJECTS,
        'categories': PROJECT_CATEGORIES,
    }

    return render(
        request,
        'website/projects.html',
        context
    )


def project_detail(request, slug):

    project = next(
        (
            item for item in PROJECTS
            if item['slug'] == slug
        ),
        None
    )

    if project is None:
        raise Http404('Project not found')

    context = {
        'project': project,
    }

    return render(
        request,
        'website/project_detail.html',
        context
    )


def about(request):
    return render(request, 'website/about.html')


def contact(request):

    if request.method == 'POST':

        form = ContactForm(request.POST)

        if form.is_valid():

            consultation = form.save(commit=False)
            consultation.source = 'Contact'
            consultation.save()

            messages.success(
                request,
                'Thank you! Your message has been received. '
                'Our team will contact you shortly.'
            )

            return redirect(
                reverse('website:contact') + '#consultation'
            )

    else:

        form = ContactForm(
            initial={'location': 'Chennai'}
        )

    return render(
        request,
        'website/contact.html',
        {'form': form}
    )