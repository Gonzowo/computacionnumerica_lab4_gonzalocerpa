"""Pregunta 3. Calcula intensidades y tasas mediante diferencias centrales."""

import csv
from fractions import Fraction
from pathlib import Path


DATA_DIR = Path(__file__).resolve().parents[1] / "data"
RESULTS_DIR = DATA_DIR.parent / "results"
TALCA_AREA_M2 = 232_000_000


def read_series(filename, time_column, value_column):
    with (DATA_DIR / filename).open(encoding="utf-8", newline="") as file:
        return {
            int(row[time_column]): Fraction(row[value_column])
            for row in csv.DictReader(file)
            if row[value_column]
        }


def central_difference(samples, t, h):
    return (samples[t + h] - samples[t - h]) / (2 * h)


def save_rate_table(filename, headers, samples, rates):
    with (RESULTS_DIR / filename).open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        for t, h, rate in rates:
            writer.writerow((t, h, f"{samples[t - h]:.4f}", f"{samples[t + h]:.4f}", f"{rate:.4f}"))


def save_flow_rate_plot(rates):
    from matplotlib.figure import Figure

    figure = Figure(figsize=(8, 4.5), layout="constrained")
    axes = figure.subplots()
    axes.plot(list(rates), [float(rate) for rate in rates.values()], color="#087e8b", marker="o")
    axes.axhline(0, color="#555555", linestyle="--", linewidth=1)
    axes.set(
        title="Tasa de variación del caudal del Maule",
        xlabel="Tiempo desde el 22 de junio (días)",
        ylabel="Q′ [(m³/s)/día]",
        xticks=list(rates),
    )
    axes.grid(axis="y", alpha=0.25)
    figure.savefig(RESULTS_DIR / "p3_variacion_caudal.png", dpi=150)


def main():
    rainfall = read_series("lluvia_talca.csv", "t_h", "lluvia_acumulada_mm")
    flows = read_series("caudal_maule.csv", "t_dias", "caudal_m3_s")

    rainfall_rates = {t: central_difference(rainfall, t, 3) for t in (6, 18, 30, 54, 78)}
    print("3.1 Intensidades con h = 3 h")
    for t, rate in rainfall_rates.items():
        print(f"    t = {t} h: ({rainfall[t + 3]:.4f} - {rainfall[t - 3]:.4f}) / 6 = {rate:.4f} mm/h")
    rain_peak = max(rainfall_rates, key=rainfall_rates.get)
    print(f"    Intensidad máxima de la tabla: {rainfall_rates[rain_peak]:.4f} mm/h a las {rain_peak} h")

    short_rate = central_difference(rainfall, 78, 1)
    print(f"3.2 P′(78) con h = 1 h: ({rainfall[79]:.4f} - {rainfall[77]:.4f}) / 2 = {short_rate:.4f} mm/h")
    print(f"    Diferencia respecto de h = 3 h: {short_rate - rainfall_rates[78]:+.4f} mm/h")

    volume_rate = rainfall_rates[rain_peak] * TALCA_AREA_M2 / 1000
    print(f"3.3 Tasa de volumen sobre Talca: {volume_rate:.4f} m³/h")

    flow_rates = {t: central_difference(flows, t, 1) for t in range(1, 8)}
    print("3.4 Tasas de variación del caudal con h = 1 día")
    for t, rate in flow_rates.items():
        print(f"    t = {t} días: ({flows[t + 1]:.4f} - {flows[t - 1]:.4f}) / 2 = {rate:.4f} (m³/s)/día")
    rising = max(flow_rates, key=flow_rates.get)
    falling = min(flow_rates, key=flow_rates.get)
    print(f"    Ascenso más rápido en el día {rising} y descenso más rápido en el día {falling}")
    for t in range(1, 7):
        if flow_rates[t] > 0 > flow_rates[t + 1]:
            print(f"    Cambio de signo positivo a negativo entre los días {t} y {t + 1}")

    RESULTS_DIR.mkdir(exist_ok=True)
    rain_rows = [(t, 3, rate) for t, rate in rainfall_rates.items()]
    rain_rows.append((78, 1, short_rate))
    save_rate_table(
        "p3_intensidad_lluvia.csv",
        ("t_h", "paso_h", "P(t-h)_mm", "P(t+h)_mm", "intensidad_mm_h"),
        rainfall, rain_rows,
    )
    save_rate_table(
        "p3_variacion_caudal.csv",
        ("t_dias", "paso_dias", "Q(t-h)_m3_s", "Q(t+h)_m3_s", "variacion_m3_s_por_dia"),
        flows, [(t, 1, rate) for t, rate in flow_rates.items()],
    )
    save_flow_rate_plot(flow_rates)


if __name__ == "__main__":
    main()
