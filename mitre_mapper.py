def map_to_mitre(vt_data, abuse_score):

    mappings = []

    if abuse_score > 70:
        mappings.append(
            {
                "id": "T1071",
                "name": "Application Layer Protocol"
            }
        )

    return mappings