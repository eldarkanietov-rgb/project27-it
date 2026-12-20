from decimal import Decimal, InvalidOperation
from django.db.models import Avg
from django.shortcuts import render, redirect, get_object_or_404
from .models import FishingSpot, CatchReport


def home(request):
    error_message = None
    from decimal import Decimal, InvalidOperation
from django.db.models import Avg
from django.shortcuts import render, redirect, get_object_or_404
from .models import FishingSpot, CatchReport


def home(request):
    error_message = None

    if request.method == 'POST':
        spot_id = request.POST.get('spot_id')
        raw_weight = request.POST.get('weight_kg', '').replace(',', '.').strip()

        try:
            weight_val = Decimal(raw_weight)
        except InvalidOperation:
            weight_val = Decimal('0')

        if not spot_id or weight_val <= Decimal('0') or weight_val > Decimal('500'):
            error_message = 'Укажи корректный вес рыбы больше 0 и до 500 кг.'
        else:
            CatchReport.objects.create(
                spot_id=spot_id,
                author_name=request.POST.get('author_name', 'Рыбак').strip() or 'Рыбак',
                fish_name=request.POST.get('fish_name', 'Рыба').strip() or 'Рыба',
                weight_kg=weight_val,
                bait=request.POST.get('bait', '').strip(),
                comment=request.POST.get('comment', '').strip(),
            )
            return redirect(f"/?spot={spot_id}")

    region_query = request.GET.get('region', '').strip()
    spots = FishingSpot.objects.all()
    if region_query:
        spots = spots.filter(region__icontains=region_query)

    selected_spot_id = request.GET.get('spot')
    featured_spot = spots.filter(id=selected_spot_id).first() or spots.first()
    latest_report = (
        featured_spot.reports.order_by('-created_at').first()
        if featured_spot
        else None
    )

    return render(
        request,
        'index.html',
        {
            'spots': spots,
            'featured_spot': featured_spot,
            'latest_report': latest_report,
            'region_query': region_query,
            'error_message': error_message,
        },
    )


def spot_detail(request, spot_id):
    spot = get_object_or_404(FishingSpot, id=spot_id)
    error_message = None

    if request.method == 'POST':
        raw_weight = request.POST.get('weight_kg', '').replace(',', '.').strip()
        try:
            weight_val = Decimal(raw_weight)
        except InvalidOperation:
            weight_val = Decimal('0')

        if weight_val <= Decimal('0') or weight_val > Decimal('500'):
            error_message = 'Укажи корректный вес рыбы больше 0 и до 500 кг.'
        else:
            CatchReport.objects.create(
                spot=spot,
                author_name=request.POST.get('author_name', 'Рыбак').strip() or 'Рыбак',
                fish_name=request.POST.get('fish_name', 'Рыба').strip() or 'Рыба',
                weight_kg=weight_val,
                bait=request.POST.get('bait', '').strip(),
                comment=request.POST.get('comment', '').strip(),
            )
            return redirect('spot_detail', spot_id=spot.id)

    reports = spot.reports.order_by('-created_at')
    avg_weight = reports.aggregate(avg=Avg('weight_kg'))['avg']

    return render(
        request,
        'spot_detail.html',
        {
            'spot': spot,
            'reports': reports,
            'avg_weight': avg_weight,
            'error_message': error_message,
        },
    )


def reports_list(request):
    fish_query = request.GET.get('fish', '').strip()
    reports = CatchReport.objects.select_related('spot').order_by('-created_at')
    if fish_query:
        reports = reports.filter(fish_name__icontains=fish_query)

    return render(
        request,
        'reports_list.html',
        {
            'reports': reports,
            'fish_query': fish_query,
        },
    )

    if request.method == 'POST':
        spot_id = request.POST.get('spot_id')
        raw_weight = request.POST.get('weight_kg', '').replace(',', '.').strip()

        try:
            weight_val = Decimal(raw_weight)
        except InvalidOperation:
            weight_val = Decimal('0')

        if not spot_id or weight_val <= Decimal('0') or weight_val > Decimal('500'):
            error_message = 'Укажи корректный вес рыбы больше 0 и до 500 кг.'
        else:
            CatchReport.objects.create(
                spot_id=spot_id,
                author_name=request.POST.get('author_name', 'Рыбак').strip() or 'Рыбак',
                fish_name=request.POST.get('fish_name', 'Рыба').strip() or 'Рыба',
                weight_kg=weight_val,
                bait=request.POST.get('bait', '').strip(),
                comment=request.POST.get('comment', '').strip(),
            )
            return redirect(f"/?spot={spot_id}")

    region_query = request.GET.get('region', '').strip()
    spots = FishingSpot.objects.all()
    if region_query:
        spots = spots.filter(region__icontains=region_query)

    selected_spot_id = request.GET.get('spot')
    featured_spot = spots.filter(id=selected_spot_id).first() or spots.first()
    latest_report = (
        featured_spot.reports.order_by('-created_at').first()
        if featured_spot
        else None
    )

    return render(
        request,
        'index.html',
        {
            'spots': spots,
            'featured_spot': featured_spot,
            'latest_report': latest_report,
            'region_query': region_query,
            'error_message': error_message,
        },
    )


def spot_detail(request, spot_id):
    spot = get_object_or_404(FishingSpot, id=spot_id)
    error_message = None

    if request.method == 'POST':
        raw_weight = request.POST.get('weight_kg', '').replace(',', '.').strip()
        try:
            weight_val = Decimal(raw_weight)
        except InvalidOperation:
            weight_val = Decimal('0')

        if weight_val <= Decimal('0') or weight_val > Decimal('500'):
            error_message = 'Укажи корректный вес рыбы больше 0 и до 500 кг.'
        else:
            CatchReport.objects.create(
                spot=spot,
                author_name=request.POST.get('author_name', 'Рыбак').strip() or 'Рыбак',
                fish_name=request.POST.get('fish_name', 'Рыба').strip() or 'Рыба',
                weight_kg=weight_val,
                bait=request.POST.get('bait', '').strip(),
                comment=request.POST.get('comment', '').strip(),
            )
            return redirect('spot_detail', spot_id=spot.id)

    reports = spot.reports.order_by('-created_at')
    avg_weight = reports.aggregate(avg=Avg('weight_kg'))['avg']

    return render(
        request,
        'spot_detail.html',
        {
            'spot': spot,
            'reports': reports,
            'avg_weight': avg_weight,
            'error_message': error_message,
        },
    )


def reports_list(request):
    fish_query = request.GET.get('fish', '').strip()
    reports = CatchReport.objects.select_related('spot').order_by('-created_at')
    if fish_query:
        reports = reports.filter(fish_name__icontains=fish_query)

    return render(
        request,
        'reports_list.html',
        {
            'reports': reports,
            'fish_query': fish_query,
        },
    )

from django.http import Http404
from django.shortcuts import render

GEAR_GUIDES = {
    "float": {
        "title": "Поплавочная удочка",
        "badge": "Для новичков",
        "icon": "🎣",
        "summary": "Универсальный набор для берега, прудов и спокойных заливов.",
        "setup": [
            "Удилище: маховое 4–6 м или болонское с катушкой.",
            "Основная леска: 0.16–0.22 мм, поводок 0.12–0.16 мм.",
            "Поплавок: 1.5–4 г под стоячую воду и лёгкий ветер.",
        ],
        "baits": "Кукуруза, червь, опарыш, перловка, тесто.",
        "tips": "Закорми точку заранее, проверь глубину и не ставь слишком грубый поводок.",
    },
    "spinning": {
        "title": "Спиннинг",
        "badge": "Хищник",
        "icon": "🪝",
        "summary": "Активная ловля на приманки для поиска хищника вдоль бровок и камыша.",
        "setup": [
            "Тест удилища: лайт/медиум (примерно 5–25 г) для начала.",
            "Шнур: PE #0.8–1.2 + флюорокарбоновый поводок.",
            "Катушка: 2500–3000 по Shimano/Daiwa.",
        ],
        "baits": "Вертушки №1–3, колеблющиеся блёсны, силикон на джиге, воблеры.",
        "tips": "Меняй скорость проводки и облавливай границы тени, коряг и смены глубин.",
    },
    "feeder": {
        "title": "Фидер / донка",
        "badge": "Дальний заброс",
        "icon": "⚙️",
        "summary": "Точная доставка прикормки в точку и стабильный клёв белой рыбы.",
        "setup": [
            "Удилище: 3.3–3.9 м с квивертипами под условия.",
            "Монтаж: инлайн или патерностер с кормушкой 30–80 г.",
            "Поводки: 30–70 см с крючками под насадку.",
        ],
        "baits": "Опарыш, червь, кукуруза, мотыль, бойлы/пеллетс.",
        "tips": "Сделай 5–8 стартовых забросов в одну точку и держи леску в лёгком натяжении.",
    },
}


def gear_detail(request, slug):
    guide = GEAR_GUIDES.get(slug)
    if not guide:
        raise Http404("Раздел снастей не найден")
    return render(request, "gear_detail.html", {"guide": guide, "slug": slug})