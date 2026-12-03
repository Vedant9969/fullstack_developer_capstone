from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from api.models import Dealer, Review, CarMake
class Command(BaseCommand):
    help = "Create sample dealerships, makes, reviews, and a demo user"
    def handle(self, *args, **kwargs):
        user, _ = User.objects.get_or_create(username="demo", defaults={"email":"demo@example.com"})
        user.set_password("DemoPass123!")
        user.save()
        samples = [
            ("Prairie Motors", "Wichita", "Kansas", "100 Main St, Wichita, KS"),
            ("Sunflower Auto", "Topeka", "Kansas", "22 State St, Topeka, KS"),
            ("Lakeside Cars", "Chicago", "Illinois", "5 Lake Ave, Chicago, IL"),
        ]
        for name, city, state, address in samples:
            dealer, _ = Dealer.objects.get_or_create(name=name, defaults={"city":city,"state":state,"address":address})
            Review.objects.get_or_create(dealer=dealer, user=user, text="Fantastic services", defaults={"rating":5})
        makes = {"Toyota":["Camry","Corolla","RAV4"], "Honda":["Civic","Accord","CR-V"], "Ford":["F-150","Escape","Mustang"]}
        for name, models in makes.items(): CarMake.objects.get_or_create(name=name, defaults={"models":models})
        self.stdout.write(self.style.SUCCESS("Demo data ready. Login: demo / DemoPass123!"))
