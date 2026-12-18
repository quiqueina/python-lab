#Cada tupla representa el día de entrada y el de salida. El día de salida no se considera ocupado.
reservations = [
    (1, 5),
    (3, 8),
    (10, 13),
    (12, 16),
    (18, 20),
    (19, 23),
    (25, 28),
]


# Combinar los intervalos solapados o contiguos.

def merge_reservations(reservations):
    if not reservations:
        return []

    # sorted devuelve una lista nueva: no modifica los datos originales
    ordered = sorted(reservations)
    merged = [ordered[0]]

    for start, end in ordered[1:]:
        last_start, last_end = merged[-1]

        if start <= last_end:  # solapa o es contiguo (5 == 5)
            merged[-1] = (last_start, max(last_end, end))
        else:
            merged.append((start, end))

    return merged

# Calcular el número de noches únicas ocupadas.

def count_occupied_nights(reservations):
    return sum(end - start for start, end in merge_reservations(reservations))
