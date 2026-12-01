"""Terminal interface for the credit-risk simulator. Works in Termux."""
from src.monte_carlo import expected_loss, simulate_credit_losses


def read_float(label: str, minimum: float | None = None,
               maximum: float | None = None) -> float:
    while True:
        try:
            value = float(input(label).strip().replace(",", "."))
            if minimum is not None and value < minimum:
                raise ValueError
            if maximum is not None and value > maximum:
                raise ValueError
            return value
        except ValueError:
            print("Valeur invalide. Réessaie.")


def read_int(label: str, minimum: int = 1) -> int:
    while True:
        try:
            value = int(input(label).strip())
            if value >= minimum:
                return value
        except ValueError:
            pass
        print(f"Entre un entier supérieur ou égal à {minimum}.")


def money(value: float) -> str:
    return f"{value:,.2f}".replace(",", " ").replace(".", ",") + " FCFA"


def credit_analysis() -> None:
    print("\n--- ANALYSE DU RISQUE DE CRÉDIT ---")
    pd = read_float("Probabilité de défaut PD (%) : ", 0, 100) / 100
    ead = read_float("Exposition au défaut EAD (FCFA) : ", 0)
    lgd = read_float("Perte en cas de défaut LGD (%) : ", 0, 100) / 100

    result = expected_loss(pd, ead, lgd)
    print("\nPERTE ATTENDUE")
    print("-" * 38)
    print(f"PD  : {pd:.2%}")
    print(f"EAD : {money(ead)}")
    print(f"LGD : {lgd:.2%}")
    print(f"EL  : {money(result)}")


def monte_carlo_analysis() -> None:
    print("\n--- SIMULATION DE MONTE-CARLO ---")
    pd = read_float("Probabilité de défaut PD (%) : ", 0, 100) / 100
    ead = read_float("Exposition au défaut EAD (FCFA) : ", 0)
    lgd = read_float("Perte en cas de défaut LGD (%) : ", 0, 100) / 100
    n = read_int("Nombre de simulations (ex. 100000) : ")
    confidence = read_float("Niveau de confiance (%) [95] : ", 0.01, 99.99) / 100

    result = simulate_credit_losses(pd, ead, lgd, n, confidence)

    print("\nRÉSULTATS DE LA SIMULATION")
    print("-" * 42)
    print(f"Perte attendue théorique : {money(result['theoretical_expected_loss'])}")
    print(f"Perte moyenne simulée    : {money(result['simulated_mean_loss'])}")
    print(f"Écart-type des pertes    : {money(result['loss_std_dev'])}")
    print(f"VaR {confidence:.0%}                 : {money(result['var'])}")
    print(f"CVaR {confidence:.0%}                : {money(result['cvar'])}")
    print(f"Fréquence de défaut      : {result['default_frequency']:.2%}")
    print(f"Nombre de simulations   : {n:,}".replace(",", " "))


def main() -> None:
    while True:
        print("\n" + "=" * 48)
        print("       FINANCIAL RISK ANALYZER")
        print("       Simulateur de risque de crédit")
        print("       Edmond ADANKANHOUNDE")
        print("=" * 48)
        print("1. Calculer la perte attendue (EL)")
        print("2. Simulation Monte-Carlo (VaR / CVaR)")
        print("3. Quitter")

        choice = input("\nChoisis une option : ").strip()
        try:
            if choice == "1":
                credit_analysis()
            elif choice == "2":
                monte_carlo_analysis()
            elif choice == "3":
                print("\nFin du programme. Merci !")
                break
            else:
                print("Option inconnue.")
        except (ValueError, KeyboardInterrupt) as error:
            if isinstance(error, KeyboardInterrupt):
                print("\nOpération interrompue.")
            else:
                print(f"Erreur : {error}")

        input("\nAppuie sur Entrée pour continuer...")


if __name__ == "__main__":
    main()
