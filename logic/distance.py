from logic.geocoding import populate_coordinates
from math import radians, sin, cos, sqrt, atan2


def haversine_km(lat1, lon1, lat2, lon2):
    """
    Calculate the distance between the buildings and the participants based on Haversine Equation
    """
    R = 6371.0
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = sin(dlat / 2)**2 + cos(lat1) * cos(lat2) * sin(dlon / 2)**2
    return R * 2 * atan2(sqrt(a), sqrt(1 - a))


def distance_checker_one(peep, centre_coor):
    lat1 = peep['Latitude']
    lon1 = peep['Longitude']

    dist = []

    for centre in centre_coor:
        lat2 = centre['Latitude']
        lon2 = centre['Longitude']

        diff = haversine_km(lat1, lon1, lat2, lon2)
        dist.append((centre['Building'], round(diff, 2)))

    dist.sort(key=lambda x: x[1])
    return dist
   

def top_N_splicing(top_N, centre_list, peep_list):
    peep_coor = populate_coordinates(peep_list)
    centre_coor = populate_coordinates(centre_list)

    results = []

    for peep in peep_coor:
        dist = distance_checker_one(peep, centre_coor)

        row = {
            "Name": peep['Name'],
            "Postal Code": peep['Postal Code']
        }

        for i in range(top_N):
            if i < len(dist):
                row[f"Building Name {i+1}"] = dist[i][0]
                row[f"Building Distance {i+1}"] = dist[i][1]
            else:
                row[f"Building Name {i+1}"] = None
                row[f"Building Distance {i+1}"] = None

        results.append(row)

    return results

