
reservations = [
    {"id": 101, "nights": 3, "revenue": 360.50, "status": "confirmed"},
    {"id": 102, "nights": 5, "revenue": 625.00, "status": "confirmed"},
    {"id": 103, "nights": 2, "revenue": 240.00, "status": "cancelled"},
    {"id": 104, "nights": 4, "revenue": 480.00, "status": "confirmed"},
    {"id": 105, "nights": 2, "revenue": 300.00, "status": "confirmed"},
    {"id": 106, "nights": 3, "revenue": 420.00, "status": "pending"},
]

available_nights = 30

def summarize_reservations(reservations, available_nights):
    if available_nights <= 0:
        raise ValueError("available_nights debe ser mayor que cero.")

    # Lista nueva: los datos originales no se modifican
    confirmed = [r for r in reservations if r["status"] == "confirmed"]

    for r in confirmed:
        if r["nights"] <= 0:
            raise ValueError(f"La reserva {r['id']} tiene noches no positivas.")
        if r["revenue"] < 0:
            raise ValueError(f"La reserva {r['id']} tiene ingresos negativos.")

    if not confirmed:
        return {
            "total_reservations": 0,
            "total_revenue": 0.0,
            "occupied_nights": 0,
            "average_stay": 0.0,
            "occupancy_rate": 0.0,
            "adr": 0.0,
            "revpar": 0.0,
            "best_reservation_id": None,
        }

    total_reservations = len(confirmed)
    total_revenue = sum(r["revenue"] for r in confirmed)
    occupied_nights = sum(r["nights"] for r in confirmed)

    if occupied_nights > available_nights:
        raise ValueError("Las noches ocupadas superan las noches disponibles.")

    # Mayor ingreso; en empate, el ID menor
    best = min(confirmed, key=lambda r: (-r["revenue"], r["id"]))
    
    # ¿Por qué el signo menos? Necesitamos dos criterios que van en direcciones opuestas: Ingreso: queremos el mayor.ID: queremos el menor. 
    # Pero min solo sabe buscar el menor. Para que "el mayor ingreso" se comporte como "el menor valor", se cambia el signo: el ingreso más grande se convierte en el número más negativo.
    
    return {
        "total_reservations": total_reservations,
        "total_revenue": round(total_revenue, 2),
        "occupied_nights": occupied_nights,
        "average_stay": round(occupied_nights / total_reservations, 2),
        "occupancy_rate": round(occupied_nights / available_nights * 100, 2),
        "adr": round(total_revenue / occupied_nights, 2),
        "revpar": round(total_revenue / available_nights, 2),
        "best_reservation_id": best["id"],
    }
