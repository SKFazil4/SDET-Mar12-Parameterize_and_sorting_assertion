from pytest_bdd import scenario
from steps.dashboard_steps import *

@scenario('../features/dashboard.feature', 'Verify products sort from Low to High')
def test_products_sort_low_to_high():
    pass

@scenario('../features/dashboard.feature', 'Verify products sort from High to Low')
def test_products_sort_high_to_low():
    pass