
import pytest
from self_storage import rent_due, access_allowed, payment_status


# ==================================================
# 1. RENT DUE TESTS
# ==================================================

def test_within_deposit_months():
    assert rent_due("small", 1, False, False) == 0


def test_unknown_unit_size():
    with pytest.raises(ValueError):
        rent_due("extra_large", 2, False, False)


def test_negative_months():
    with pytest.raises(ValueError):
        rent_due("small", -1, False, False)


def test_member_extra_covered_month():
    assert rent_due("small", 3, False, True) == 80


def test_large_unit_member_no_extra_coverage():
    assert rent_due("large", 4, False, True) == 80


def test_non_member_medium_unit():
    assert rent_due("medium", 4, False, False) == 160


def test_climate_controlled_rate():
    assert rent_due("small", 3, True, False) == 240


def test_extra_months_over_six_non_climate():
    assert rent_due("small", 8, False, False) == 490


def test_extra_months_over_six_climate():
    assert rent_due("small", 8, True, False) == 735


def test_member_with_large_unit_long_duration():
    assert rent_due("large", 10, True, True) == 735


# ==================================================
# 2. ACCESS ALLOWED TESTS
# ==================================================

def test_access_allowed():
    assert access_allowed(12, 1, False) is True


def test_owner_access_within_visitor_limit():
    assert access_allowed(23, 4, True) is True


def test_owner_access_exceeds_visitor_limit():
    assert access_allowed(12, 5, True) is False


def test_non_owner_before_opening_hours():
    assert access_allowed(5, 1, False) is False


def test_non_owner_after_closing_hours():
    assert access_allowed(23, 1, False) is False


def test_non_owner_at_opening_boundary():
    assert access_allowed(6, 2, False) is True


def test_non_owner_at_closing_boundary():
    assert access_allowed(22, 2, False) is True


def test_non_owner_exceeds_visitor_limit():
    assert access_allowed(12, 3, False) is False


def test_non_owner_zero_visitors():
    assert access_allowed(12, 0, False) is True


# ==================================================
# 3. PAYMENT STATUS TESTS
# ==================================================

def test_autopay_current():
    assert payment_status(0, True, False) == "current"


def test_manual_payment_current():
    assert payment_status(5, False, False) == "current"


def test_payment_in_grace_period():
    assert payment_status(-1, True, False) == "grace"


def test_payment_in_lien_status():
    assert payment_status(-16, True, False) == "lien"


def test_prior_late_payment_increases_cutoff():
    assert payment_status(5, True, True) == "grace"


def test_manual_payment_with_prior_late():
    assert payment_status(14, False, True) == "grace"


def test_manual_payment_lien_status():
    assert payment_status(-11, False, False) == "lien"


def test_prior_late_payment_current():
    assert payment_status(10, True, True) == "current"


def test_prior_late_payment_lien():
    assert payment_status(-6, True, True) == "lien"
