def assess_basic_travel_risks(destination: str, season: str) -> dict:
    destination_normalized = destination.lower().strip()
    season_normalized = season.lower().strip()
    risks = []

    if "cusco" in destination_normalized or "machu picchu" in destination_normalized:
        risks.append("Considerar prevención contra el mal de altura y aclimatación gradual.")
    if "rain" in season_normalized or "lluvia" in season_normalized:
        risks.append("Llevar ropa impermeable y verificar el estado de las carreteras.")
    if "high" in season_normalized or "alta" in season_normalized:
        risks.append("Reservar hoteles y entradas con anticipación.")
    if not risks:
        risks.append("Revisar clima local, transporte y documentación estándar.")

    return {
        "status": "success",
        "destination": destination,
        "season": season,
        "risks": risks,
    }