import pytest

from src.monte_carlo import expected_loss, simulate_credit_losses


def test_expected_loss_example():
    assert expected_loss(0.05, 10_000_000, 0.40) == 200_000


def test_simulation_is_reproducible_with_seed():
    first = simulate_credit_losses(0.05, 1_000_000, 0.40, 20_000, seed=123)
    second = simulate_credit_losses(0.05, 1_000_000, 0.40, 20_000, seed=123)
    assert first == second


def test_zero_default_probability_has_zero_losses():
    result = simulate_credit_losses(0, 500_000, 0.35, 1_000, seed=7)
    assert result["simulated_mean_loss"] == 0
    assert result["var"] == 0
    assert result["cvar"] == 0


@pytest.mark.parametrize(
    "pd, ead, lgd",
    [(-0.1, 100, 0.2), (1.1, 100, 0.2), (0.2, -1, 0.2),
     (0.2, 100, -0.1), (0.2, 100, 1.1)],
)
def test_invalid_financial_inputs_are_rejected(pd, ead, lgd):
    with pytest.raises(ValueError):
        expected_loss(pd, ead, lgd)


def test_invalid_simulation_count_is_rejected():
    with pytest.raises(ValueError):
        simulate_credit_losses(0.1, 1000, 0.4, n_simulations=0)
