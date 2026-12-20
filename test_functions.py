from penguin_functions import get_cv, get_average_cv


def test_cv_expresses_sd_as_a_percentage_of_the_mean():
    assert get_cv(5, 40) == 12.5


def test_cv_is_zero_when_sd_is_zero():
    assert get_cv(0, 40) == 0


def test_average_cv_weights_three_measurements_equally():
    assert get_average_cv([2, 5, 11]) == 6


def test_average_cv_of_one_value_returns_that_value():
    assert get_average_cv([7.5]) == 7.5
