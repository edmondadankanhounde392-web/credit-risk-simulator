"""Monte Carlo tools for a simple, pedagogical credit-risk model.

The model assumes independent Bernoulli defaults with a fixed EAD and LGD.
It is intended for learning and portfolio demonstration, not lending decisions.
"""
from math import ceil
from random import Random
from statistics import fmean, pstdev


def expected_loss(pd: float, ead: float, lgd: float) -> float:
    """Return theoretical expected loss: PD * EAD * LGD."""
    _validate_inputs(pd, ead, lgd)
    return pd * ead * lgd


def _validate_inputs(pd: float, ead: float, lgd: float) -> None:
    if not 0.0 <= pd <= 1.0:
        raise ValueError("PD must be between 0 and 1.")
    if ead < 0:
        raise ValueError("EAD cannot be negative.")
    if not 0.0 <= lgd <= 1.0:
        raise ValueError("LGD must be between 0 and 1.")


def simulate_credit_losses(
    pd: float,
    ead: float,
    lgd: float,
    n_simulations: int = 100_000,
    confidence: float = 0.95,
    seed: int | None = None,
) -> dict[str, float]:
    """Simulate portfolio losses and calculate VaR and empirical CVaR.

    VaR uses the nearest-rank empirical quantile. CVaR is the mean of the
    worst (1-confidence) fraction of simulated outcomes.
    """
    _validate_inputs(pd, ead, lgd)
    if n_simulations < 1:
        raise ValueError("The number of simulations must be positive.")
    if not 0.0 < confidence < 1.0:
        raise ValueError("Confidence must be strictly between 0 and 1.")

    rng = Random(seed)
    loss_if_default = ead * lgd
    losses = [
        loss_if_default if rng.random() < pd else 0.0
        for _ in range(n_simulations)
    ]

    ordered = sorted(losses)
    var_index = max(0, ceil(confidence * n_simulations) - 1)
    tail_size = max(1, ceil((1.0 - confidence) * n_simulations))
    worst_losses = sorted(losses, reverse=True)[:tail_size]

    return {
        "theoretical_expected_loss": expected_loss(pd, ead, lgd),
        "simulated_mean_loss": fmean(losses),
        "loss_std_dev": pstdev(losses),
        "var": ordered[var_index],
        "cvar": fmean(worst_losses),
        "default_frequency": sum(loss > 0 for loss in losses) / n_simulations,
        "n_simulations": float(n_simulations),
        "confidence": confidence,
    }
