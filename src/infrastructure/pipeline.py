# Imports futurs des modules de tes coéquipiers (à décommenter quand ils seront prêts)
# from src.defense.normalizer import normalize_text
# from src.safety.anonymizer import anonymize_data

async def run_security_pipeline(raw_prompt: str) -> dict:
    """
    Orchestre le pipeline de sécurité :
    1. Soulymane (defense/normalizer.py) : Nettoyage des attaques syntaxiques et homoglyphes.
    2. Djafarou (safety/anonymizer.py) : Masquage des données personnelles (PII).
    """
    alerts = []
    
    # Étape 1 : Normalisation (Soulymane)
    # normalized_text = normalize_text(raw_prompt)
    normalized_text = raw_prompt # Simulation temporaire
    
    # Étape 2 : Anonymisation / Conformité (Djafarou)
    # processed_text, pii_detected = anonymize_data(normalized_text)
    processed_text = normalized_text # Simulation temporaire
    
    status = "SAFE"
    # if pii_detected:
    #     status = "ANONYMIZED"
    #     alerts.append("PII detected and masked")

    return {
        "status": status,
        "processed_prompt": processed_text,
        "alerts": alerts
    }