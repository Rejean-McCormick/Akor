"""Pedagogical review only: do not translate suggestions into permissions."""
from __future__ import annotations
def review_education_plan(plan: dict, course: dict | None = None) -> dict:
    if plan.get("format") != "koa.education-plan/1":
        raise ValueError("Composition inconnue")
    steps = plan["steps"]
    warnings = []
    for role in plan["roles"]:
        owned = [s for s in steps if s["role"] == role]
        if not owned:
            warnings.append(f"{role}: rôle sans tâche obligatoire")
        elif not any(not s["depends_on"] for s in owned):
            warnings.append(f"{role}: prévoir une préparation hors chemin critique")
    if course and not any(course["id"] in s["curriculum_ids"] for s in steps):
        warnings.append("Le cours sélectionné n'est pas directement référencé par les étapes; l'association exige une revue explicite.")
    if plan["fragments"]:
        warnings.append("Vérifier que tout indice est réellement utile; autoriser seulement le destinataire prévu.")
    warnings.extend(["Adapter la charge et les consignes au groupe; aucune aptitude déduite des rôles.",
                     "Défis et médiation facultatifs, aucun effet automatique sur les notes, les droits ou l'affectation."])
    return {"format":"akor.education-review/1","review_only":True,"runtime_authority":False,
            "mission_id":plan["mission_id"],"warnings":warnings,"course_id":course["id"] if course else None,
            "required_review":["consignes","charge des rôles","jointures","cours et preuves","outils et alternative","ressources publiques et indices privés","identités et accès"]}
