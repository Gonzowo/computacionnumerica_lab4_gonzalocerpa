"""Pregunta 5. Calcula volúmenes de lluvia y recupera el resultado del trapecio."""

import csv
from fractions import Fraction

from p1_newton import (
    NODES,
    RAIN_FILE,
    RECOVERED_RAIN,
    TARGET_TIME,
    divided_differences,
    evaluate_newton,
    load_rainfall,
)
from p3_derivacion import TALCA_AREA_M2, read_series
from p4_integracion import integrate_blocks


POOL_VOLUME_M3 = 2_500
MILLIMETERS_PER_METER = 1_000
RESULTS_DIR = RAIN_FILE.parent.parent / "results"


def main():
    rainfall = load_rainfall(RAIN_FILE)
    accumulated_rain = rainfall[96] - rainfall[0]
    volume = accumulated_rain * TALCA_AREA_M2 / MILLIMETERS_PER_METER
    pools = volume / POOL_VOLUME_M3

    print("5.1 Volumen de lluvia sobre Talca")
    print(f"    P(96) - P(0) = {accumulated_rain:.4f} mm")
    print(f"    V = ({accumulated_rain:.4f} mm / {MILLIMETERS_PER_METER} mm/m) "
          f"× {TALCA_AREA_M2} m² = {volume:.4f} m³")
    print(f"    V / {POOL_VOLUME_M3} m³ por piscina = {pools:.4f} piscinas olímpicas")

    columns = divided_differences(NODES, [rainfall[node] for node in NODES])
    backward_coefficients = [column[-1] for column in columns]
    estimated_rain = evaluate_newton(TARGET_TIME, NODES[::-1], backward_coefficients)
    estimated_daily = (estimated_rain - rainfall[24], rainfall[72] - estimated_rain)
    recovered_daily = (RECOVERED_RAIN - rainfall[24], rainfall[72] - RECOVERED_RAIN)

    print("5.2 Lluvia diaria con P(48) estimado y recuperado")
    print(f"    P(24) = {rainfall[24]:.4f} mm y P(72) = {rainfall[72]:.4f} mm")
    print(f"    P(48) estimado = {estimated_rain:.4f} mm y recuperado = {RECOVERED_RAIN:.4f} mm")
    daily_rows = []
    for day, estimate, recovered in zip((23, 24), estimated_daily, recovered_daily, strict=True):
        change = recovered - estimate
        print(f"    {day} de junio: estimado {estimate:.4f} mm, recuperado {recovered:.4f} mm, "
              f"cambio {change:+.4f} mm")
        daily_rows.append((f"2023-06-{day}", f"{estimate:.4f}", f"{recovered:.4f}", f"{change:.4f}"))

    RESULTS_DIR.mkdir(exist_ok=True)
    with (RESULTS_DIR / "p5_lluvia_diaria.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(("fecha", "lluvia_estimada_mm", "lluvia_con_dato_recuperado_mm", "cambio_mm"))
        writer.writerows(daily_rows)

    print("5.3 Teorema Fundamental del Cálculo")
    print(f"    ∫ de 0 a 96 h de i(t) dt = P(96) - P(0) = {accumulated_rain:.4f} mm")
    print("    En la Pregunta 3 se deriva la lluvia acumulada para estimar la intensidad.")
    print("    En la Pregunta 4 se integra el caudal en segundos para obtener el volumen.")

    flows = read_series("caudal_maule.csv", "t_dias", "caudal_m3_s")
    trapezoid_volume = sum(
        block_volume for _, _, block_volume in integrate_blocks(flows, (1, 1), Fraction(1, 2))
    )
    print(f"5.4 Para estos datos, se prefiere el trapecio ({trapezoid_volume:.4f} Mm³).")
    print("    En orden compuesto, trapecio es O(h²), ambas reglas de Simpson son O(h⁴) "
          "y Newton-Cotes con n = 4 es O(h⁶), para funciones suficientemente suaves.")
    print("    El trapecio usa tramos de un día y requiere menos supuestos sobre la forma del caudal "
          "entre los promedios diarios.")


if __name__ == "__main__":
    main()
